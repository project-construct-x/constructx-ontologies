from pathlib import Path

import pytest
import yaml
from pyshacl import validate
from rdflib import Graph, Literal, Namespace, OWL, RDF, RDFS, SKOS, URIRef
from rdflib.namespace import DCTERMS

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/domain/delivery"
VOCAB = ROOT / "datasets/reference/vocabularies/delivery-role"
PART = Namespace("https://w3id.org/constructx/participation#")
ROLE = Namespace("https://www.construct-x.org/vocab/delivery-role#")
CONTACT = Namespace("https://w3id.org/constructx/contact#")
DOC = Namespace("https://w3id.org/constructx/document#")
ORG = Namespace("https://w3id.org/constructx/organization#")
EX = Namespace("https://example.org/delivery-note/")
SCHEME = URIRef(str(ROLE).removesuffix("#"))
EXPECTED_ROWS = {
    ROLE.SellerRole: {63},
    ROLE.ShipperRole: {99},
    ROLE.BuyerRole: {135},
    ROLE.ReceiverRole: {170},
    ROLE.CarrierRole: {19, 244},
    ROLE.PickupPartyRole: {23, 247},
    ROLE.ManufacturerRole: {355},
    ROLE.IssuerRole: {391},
}
EXPECTED_ROLES = set(EXPECTED_ROWS) | {ROLE.DriverRole}


def vocabulary() -> Graph:
    return Graph().parse(VOCAB / "delivery-role.ttl", format="turtle")


def test_roles_are_sourced_bilingual_participation_values() -> None:
    graph = vocabulary()
    metadata = yaml.safe_load((VOCAB / "dataset.yaml").read_text(encoding="utf-8"))
    assert set(graph.subjects(RDF.type, PART.Role)) == EXPECTED_ROLES
    assert set(graph.objects(SCHEME, SKOS.hasTopConcept)) == EXPECTED_ROLES
    assert metadata["version_iri"] == f"{SCHEME}/{metadata['version']}"
    assert (SCHEME, OWL.versionIRI, URIRef(metadata["version_iri"])) in graph
    assert (SCHEME, OWL.versionInfo, Literal(metadata["version"])) in graph
    assert not list(graph.triples((None, OWL.imports, None)))
    assert not list(graph.triples((None, OWL.sameAs, None)))
    assert not list(graph.triples((None, SKOS.exactMatch, None)))
    for role in EXPECTED_ROLES:
        assert (role, RDF.type, SKOS.Concept) in graph
        assert (role, RDF.type, OWL.Class) not in graph
        assert (role, SKOS.inScheme, SCHEME) in graph
        for prop in (SKOS.prefLabel, SKOS.definition, SKOS.scopeNote):
            assert {value.language for value in graph.objects(role, prop)} == {"de", "en"}
    for role, rows in EXPECTED_ROWS.items():
        sources = list(graph.objects(role, DCTERMS.source))
        assert {str(graph.value(source, DCTERMS.identifier)) for source in sources} == {
            f"'Catalogue 1LS PRO 1.0'!A{row}:E{row}" for row in rows
        }
        for source in sources:
            assert str(graph.value(source, RDF.value)).startswith("/*Advice/")
            assert {value.language for value in graph.objects(source, RDFS.label)} == {"de", "en"}


def test_driver_role_is_an_explicit_extension_not_an_invented_excel_mapping():
    graph = vocabulary()
    assert (ROLE.DriverRole, SKOS.prefLabel, Literal("Fahrer", lang="de")) in graph
    assert (ROLE.DriverRole, SKOS.notation, Literal("driver")) in graph
    assert not list(graph.objects(ROLE.DriverRole, DCTERMS.source))
    assert {value.language for value in graph.objects(ROLE.DriverRole, SKOS.changeNote)} == {"de", "en"}
    for predicate in (OWL.sameAs, SKOS.exactMatch, OWL.equivalentClass):
        assert not list(graph.objects(ROLE.DriverRole, predicate))


def test_original_source_whitespace_is_preserved() -> None:
    graph = vocabulary()
    seller_source = graph.value(ROLE.SellerRole, DCTERMS.source)
    receiver_source = graph.value(ROLE.ReceiverRole, DCTERMS.source)
    assert str(graph.value(seller_source, RDF.value)).endswith("\n")
    assert (receiver_source, RDFS.label, Literal("Empf\u00e4nger ", lang="de")) in graph
    assert (ROLE.ReceiverRole, SKOS.prefLabel, Literal("Empf\u00e4nger", lang="de")) in graph


def core_graphs() -> tuple[Graph, Graph, Graph]:
    data = vocabulary()
    data.parse(MODULE / "examples/core-integration.ttl", format="turtle")
    for dataset in ("address-roles", "contact-channel", "contact-purpose",
                    "contact-usage", "document-type", "document-status"):
        folder = ROOT / "datasets/reference/vocabularies" / dataset
        metadata = yaml.safe_load((folder / "dataset.yaml").read_text(encoding="utf-8"))
        data.parse(folder / metadata["artifacts"]["data"], format="turtle")
    ontology, shapes = Graph(), Graph()
    for module in ("agent", "organization", "participation", "contact",
                   "address", "document", "identifier"):
        folder = ROOT / "modules/core" / module
        metadata = yaml.safe_load((folder / "module.yaml").read_text(encoding="utf-8"))
        ontology.parse(folder / metadata["artifacts"]["ontology"], format="turtle")
        core_shapes = metadata["artifacts"].get("core_shapes")
        if core_shapes:
            shapes.parse(folder / core_shapes, format="turtle")
    return data, ontology, shapes


def check(data: Graph, ontology: Graph, shapes: Graph):
    return validate(data_graph=data, ont_graph=ontology, shacl_graph=shapes,
                    inference="none", do_owl_imports=False)


def test_core_integration_example_preserves_shared_actor_and_role_contacts() -> None:
    data, ontology, shapes = core_graphs()
    conforms, _, report = check(data, ontology, shapes)
    assert conforms, report
    assert data.value(EX.seller, PART.hasParticipant) == data.value(EX.shipper, PART.hasParticipant)
    assert data.value(EX.seller, CONTACT.hasContactPoint) != data.value(EX.shipper, CONTACT.hasContactPoint)
    results = list(data.query("""
        PREFIX p: <https://w3id.org/constructx/participation#>
        SELECT ?role WHERE {
          ?participation p:hasContext <https://example.org/delivery-note/delivery> ;
                         p:hasRole ?role .
        }
    """))
    assert {row.role for row in results} == {ROLE.SellerRole, ROLE.ShipperRole}


@pytest.mark.parametrize("role", sorted(EXPECTED_ROLES), ids=lambda role: str(role).split("#")[-1])
def test_each_delivery_role_is_accepted_by_participation_core(role: URIRef) -> None:
    data, ontology, _ = core_graphs()
    data.set((EX.seller, PART.hasRole, role))
    # Remove the second Participation to keep this an isolated role-typing check.
    data.remove((EX.shipper, None, None))
    data.remove((None, PART.hasParticipation, EX.shipper))
    shapes = Graph().parse(ROOT / "modules/core/participation/shapes/conx-part-core.shacl.ttl")
    conforms, _, report = check(data, ontology, shapes)
    assert conforms, report


@pytest.mark.parametrize("defect", ["missing-context", "duplicate-role", "missing-contact-method", "missing-organization-name", "missing-document-target"])
def test_core_integration_rejects_broken_contracts(defect: str) -> None:
    data, ontology, shapes = core_graphs()
    if defect == "missing-context":
        data.remove((EX.seller, PART.hasContext, None))
    elif defect == "duplicate-role":
        data.set((EX.shipper, PART.hasRole, ROLE.SellerRole))
    elif defect == "missing-contact-method":
        data.remove((EX.sales, CONTACT.hasContactMethod, None))
    elif defect == "missing-organization-name":
        data.remove((EX["betonwerk-west"], ORG.name, None))
    else:
        data.remove((EX["report-reference"], DOC.referencesDocument, None))
    conforms, _, report = check(data, ontology, shapes)
    assert not conforms, report
