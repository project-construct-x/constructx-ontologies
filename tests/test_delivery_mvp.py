import json
from functools import lru_cache
from pathlib import Path

import pytest
import yaml
from pyshacl import validate
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, SKOS, URIRef, XSD
from rdflib.namespace import DCTERMS

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/domain/delivery"
DN = Namespace("https://w3id.org/constructx/delivery#")
EX = Namespace("https://example.org/delivery-note-mvp/")
SCHEMA = Namespace("https://schema.org/")
QUDT = Namespace("http://qudt.org/schema/qudt/")
UNIT = Namespace("http://qudt.org/vocab/unit/")
PART = Namespace("https://w3id.org/constructx/participation#")
CONTACT = Namespace("https://w3id.org/constructx/contact#")
PERSON = Namespace("https://w3id.org/constructx/person#")
VSO = Namespace("https://w3id.org/constructx/vso#")
DOC = Namespace("https://w3id.org/constructx/document#")
ADMS = Namespace("http://www.w3.org/ns/adms#")
ROLE = Namespace("https://www.construct-x.org/vocab/delivery-role#")
CORE = ("agent", "person", "organization", "participation", "contact",
        "address", "document", "identifier", "vso")


@lru_cache
def contracts():
    ontology = Graph().parse(MODULE / "ontology/conx-del.ttl")
    shapes = Graph().parse(MODULE / "shapes/conx-del-core.shacl.ttl")
    reference = Graph()
    for module in CORE:
        folder = ROOT / "modules/core" / module
        artifacts = yaml.safe_load((folder / "module.yaml").read_text(encoding="utf-8-sig"))["artifacts"]
        ontology.parse(folder / artifacts["ontology"])
        if artifacts.get("core_shapes"):
            shapes.parse(folder / artifacts["core_shapes"])
    for file in (ROOT / "datasets/reference/vocabularies").glob("*/dataset.yaml"):
        artifact = yaml.safe_load(file.read_text(encoding="utf-8-sig"))["artifacts"]["data"]
        reference.parse(file.parent / artifact)
    return ontology, shapes, reference


def example(name="delivery-mvp.ttl"):
    return Graph().parse(MODULE / "examples" / name)


def mvp_fixture():
    """Validate the actual migrated artifact without repairing it in memory."""
    return example()


def check(data):
    ontology, shapes, reference = contracts()
    return validate(data + reference, ont_graph=ontology, shacl_graph=shapes,
                    inference="none", do_owl_imports=False)


@pytest.mark.parametrize("name", ["minimal.ttl", "all-role-participations.ttl",
                                "delivery-header.ttl", "core-integration.ttl",
                                "delivery-mvp.ttl", "LS Baresel.ttl", "LS MWS.ttl"])
def test_examples_without_legacy_quantities_validate_offline(name):
    conforms, _, report = check(example(name))
    assert conforms, report


@pytest.mark.parametrize("defect", [
    "missing-items", "numeric-line-number",
    "missing-item", "literal-item", "untyped-item", "duplicate-item",
    "quantity-without-unit", "quantity-without-value", "quantity-string",
    "quantity-two-values", "quantity-empty-unit", "quantity-untyped",
    "empty-weighing", "empty-weighing-text", "invalid-weighing-date", "literal-weight",
    "empty-reference", "literal-reference-target", "empty-order-reference",
    "empty-order-line", "numeric-order-line", "literal-consignment",
    "missing-contact-method", "person-without-name", "role-wrong-context",
    "document-without-target", "vso-state-without-value", "vso-two-owners",
])
def test_mvp_rejects_broken_contracts(defect):
    data = mvp_fixture()
    if defect == "missing-items":
        data.remove((EX.delivery, DN.hasItem, None))
    elif defect == "numeric-line-number":
        data.set((EX.item1, DN.sourceLineNumber, Literal(1)))
    elif defect == "missing-item":
        data.remove((EX.delivery, DN.hasItem, EX.item1))
    elif defect == "literal-item":
        data.set((EX.delivery, DN.hasItem, Literal("item")))
    elif defect == "untyped-item":
        data.remove((EX.item1, RDF.type, DN.Item))
    elif defect == "duplicate-item":
        data.add((EX.secondDelivery, RDF.type, DN.Delivery))
        data.add((EX.secondDelivery, DN.hasItem, EX.item2))
    elif defect == "quantity-without-unit":
        data.remove((EX.amount, QUDT.hasUnit, None))
    elif defect == "quantity-without-value":
        data.remove((EX.amount, SCHEMA.value, None))
    elif defect == "quantity-string":
        data.set((EX.amount, SCHEMA.value, Literal("8")))
    elif defect == "quantity-two-values":
        data.add((EX.amount, SCHEMA.value, Literal("9", datatype=XSD.decimal)))
    elif defect == "quantity-empty-unit":
        data.set((EX.amount, QUDT.hasUnit, Literal(" ")))
    elif defect == "quantity-untyped":
        data.remove((EX.amount, RDF.type, SCHEMA.QuantitativeValue))
    elif defect == "empty-weighing":
        data.remove((EX["raw-weighing"], DN.weighingNote, None))
    elif defect == "empty-weighing-text":
        data.set((EX["raw-weighing"], DN.weighingNote, Literal(" ")))
    elif defect == "invalid-weighing-date":
        data.add((EX.weighing, DN.weighingDate, Literal("yesterday")))
    elif defect == "literal-weight":
        data.set((EX.weighing, DN.hasNetWeight, Literal("19000")))
    elif defect == "empty-reference":
        data.remove((EX["unknown-reference"], DN.referenceText, None))
    elif defect == "literal-reference-target":
        data.add((EX["unknown-reference"], DN.hasReferenceTarget, Literal("target")))
    elif defect == "empty-order-reference":
        data.remove((EX.order1, ADMS.identifier, None))
    elif defect in ("empty-order-line", "numeric-order-line"):
        target = data.value(EX.item3, DN.hasOrderLineReference)
        data.remove((target, DN.orderLineNumber, None))
        if defect == "numeric-order-line":
            data.add((target, DN.orderLineNumber, Literal(20)))
    elif defect == "literal-consignment":
        data.add((EX.shipment, DN.hasConsignment, Literal("C1")))
    elif defect == "missing-contact-method":
        data.remove((EX["person-contact"], CONTACT.hasContactMethod, None))
    elif defect == "person-without-name":
        data.remove((EX.person, PERSON.givenName, None))
    elif defect == "role-wrong-context":
        data.set((EX.carrier1, PART.hasContext, EX.note))
    elif defect == "document-without-target":
        data.remove((EX["report-reference"], DCTERMS.references, None))
        data.remove((EX["report-reference"], DOC.hasDistribution, None))
    elif defect == "vso-state-without-value":
        data.remove((EX["strength-value"], SCHEMA.value, None))
    elif defect == "vso-two-owners":
        data.add((EX.item2, VSO.hasProperty, EX.strength))
    conforms, _, report = check(data)
    assert not conforms, report


@pytest.mark.parametrize("variant", [
    "without-weighing", "text-only-reference", "number-only-reference", "target-only-reference",
    "text-only-accounting", "order-line-with-order", "unit-iri", "repeated-number-other-note",
    "unknown-core-role", "only-quantity-not-vso", "without-source-number",
])
def test_simple_mvp_variants_remain_valid(variant):
    data = mvp_fixture()
    if variant == "without-weighing":
        data.remove((None, DN.hasWeighing, None))
    elif variant in ("text-only-reference", "number-only-reference", "target-only-reference"):
        target = EX["unknown-reference"]
        data.remove((target, DN.referenceText, None))
        if variant == "text-only-reference":
            data.add((target, DN.referenceText, Literal("Unbekannter Bezug")))
        elif variant == "target-only-reference":
            data.add((target, DN.hasReferenceTarget, EX["unknown-resource"]))
        else:
            identifier = BNode()
            data.add((target, ADMS.identifier, identifier))
            data.add((identifier, RDF.type, ADMS.Identifier))
            data.add((identifier, SKOS.notation, Literal("0077")))
    elif variant == "text-only-accounting":
        data.remove((EX["cost-centre"], ADMS.identifier, None))
        data.remove((EX["cost-centre"], DN.referenceKind, None))
        data.add((EX["cost-centre"], DN.referenceText, Literal("0042")))
    elif variant == "order-line-with-order":
        target = data.value(EX.item3, DN.hasOrderLineReference)
        data.add((target, DN.referencesOrder, EX.order2))
    elif variant == "unit-iri":
        data.set((EX.amount, QUDT.hasUnit, UNIT.M3))
    elif variant == "repeated-number-other-note":
        data.add((EX.note2, RDF.type, DN.Delivery))
        data.add((EX.note2, DN.hasItem, EX.item4))
        data.add((EX.item4, RDF.type, DN.Item))
        data.add((EX.item4, DN.sourceLineNumber, Literal("001")))
    elif variant == "without-source-number":
        data.remove((None, DN.sourceLineNumber, None))
    elif variant == "unknown-core-role":
        data.remove((EX.consignment1, DN.hasCarrierParticipation, EX.carrier1))
        data.add((EX.consignment1, PART.hasParticipation, EX.carrier1))
        data.set((EX.carrier1, PART.hasRole, EX.role))
        data.add((EX.role, RDF.type, PART.Role))
        data.add((EX.role, RDF.type, SKOS.Concept))
    elif variant == "only-quantity-not-vso":
        data.remove((EX.item1, VSO.hasProperty, None))
        data.remove((EX.strength, None, None))
        data.remove((EX["strength-value"], None, None))
        assert (EX.amount, RDF.type, VSO.PropertyState) not in data
    conforms, _, report = check(data)
    assert conforms, report


def test_separate_contexts_and_leading_zeros_are_preserved():
    data = mvp_fixture()
    assert data.value(EX.seller, PART.hasParticipant) == data.value(EX.shipper, PART.hasParticipant)
    assert set(data.objects(EX.shipment, DN.hasConsignment)) == {EX.consignment1, EX.consignment2}
    assert data.value(EX.carrier1, PART.hasContext) != data.value(EX.carrier2, PART.hasContext)
    assert data.value(EX.shipper, DN.hasContactPerson) == EX.person
    assert data.value(EX.person, CONTACT.hasContactPoint) == EX["person-contact"]
    assert data.value(data.value(EX.order1, ADMS.identifier), SKOS.notation) == Literal("004711")
    assert data.value(EX.item1, DN.hasDeliveredQuantity) != data.value(EX.weighing, DN.hasNetWeight)


def test_all_catalogue_rows_have_sourced_targets_or_explicit_exclusion():
    mapping = json.loads((MODULE / "mappings/one-delivery-note-fields.json").read_text(encoding="utf-8"))
    source = Graph().parse(MODULE / "mappings/one-delivery-note-fields.ttl")
    ontology, _, vocabulary = contracts()
    terms = ontology + vocabulary
    assert [r["row"] for r in mapping["rows"]] == list(range(2, 427))
    assert {r["row"] for r in mapping["rows"] if r["status"] == "excluded"} == {4, 7, 352}
    assert sum(r["status"] == "vso" for r in mapping["rows"]) == 54
    for row in mapping["rows"]:
        assert len(row["cells"]) == 5
        assert row["owner"] and row["datatype"] and row["cardinality"]
        origin = URIRef(row["source_iri"])
        assert str(source.value(origin, DCTERMS.identifier)) == f"'Catalogue 1LS PRO 1.0'!A{row['row']}:E{row['row']}"
        for index, prop, lang in ((0, RDFS.label, "de"), (1, DCTERMS.description, "de"),
                                  (2, RDFS.label, "en"), (3, DCTERMS.description, "en"),
                                  (4, RDF.value, None)):
            if row["cells"][index] is not None:
                assert (origin, prop, Literal(row["cells"][index], lang=lang)) in source
        if row["status"] == "excluded":
            assert not row["targets"]
            continue
        assert row["targets"]
        for target in row["targets"]:
            prefix, local = target.split(":", 1)
            iri = URIRef(mapping["prefixes"][prefix] + local)
            assert (iri, DCTERMS.source, origin) in source
            if prefix.startswith("conx-") or prefix in ("del-role", "del-feature"):
                assert (iri, RDF.type, None) in terms, target
    assert not list(source.triples((None, RDF.type, OWL.Class)))


def test_carrier_contact_fields_are_not_assigned_to_preceding_pickup_party():
    mapping = json.loads((MODULE / "mappings/one-delivery-note-fields.json").read_text(encoding="utf-8"))
    rows = {r["row"]: r for r in mapping["rows"]}
    for number in (*range(24, 63), *range(248, 278)):
        assert rows[number]["context"].startswith("Transporteur")
        assert "Abholer" not in rows[number]["owner"]
    assert rows[23]["targets"][-1] == "del-role:PickupPartyRole"
    assert rows[247]["targets"][-1] == "del-role:PickupPartyRole"


def test_tbox_is_domain_only_and_versioned_imports_match_metadata_and_lock():
    graph = Graph().parse(MODULE / "ontology/conx-del.ttl")
    metadata = yaml.safe_load((MODULE / "module.yaml").read_text(encoding="utf-8-sig"))
    lock = yaml.safe_load((ROOT / "network/imports.lock.yaml").read_text(encoding="utf-8-sig"))["dependencies"]
    expected = {URIRef(d["version_iri"]) for d in metadata["dependencies"] if d["relation"] == "imported"}
    assert set(graph.objects(None, OWL.imports)) == expected
    assert expected == {URIRef(lock["conx_" + name]["version_iri"]) for name in CORE}
    for kind in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty):
        for term in graph.subjects(RDF.type, kind):
            if isinstance(term, URIRef):
                assert str(term).startswith(str(DN)), term
                assert {x.language for x in graph.objects(term, RDFS.label)} == {"de", "en"}
    assert not list(graph.subjects(RDF.type, OWL.NamedIndividual))
    assert not list(graph.subjects(RDF.type, SKOS.Concept))
    for removed in ("Receipt", "ReceiptLine", "DeliveryPartyAssignment", "Person",
                    "Organization", "Contact", "Address", "DocumentReference", "Attachment",
                    "DeliveryProfile", "StandardProfile", "BulkProfile", "ConcreteProfile"):
        assert not list(graph.predicate_objects(DN[removed]))
    assert (DN.Delivery, RDFS.subClassOf, DOC.Document) not in graph
    assert (DN.Delivery, OWL.disjointWith, DOC.Document) in graph
    assert (DN.hasOrderReference, RDFS.subPropertyOf, DOC.hasDocumentReference) not in graph


def test_shacl_graph_is_valid_shacl():
    ontology, shapes, reference = contracts()
    conforms, _, report = validate(mvp_fixture() + reference, ont_graph=ontology,
                                   shacl_graph=shapes, meta_shacl=True,
                                   inference="none", do_owl_imports=False)
    assert conforms, report
