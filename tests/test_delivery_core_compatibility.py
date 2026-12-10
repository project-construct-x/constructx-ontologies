import json

import pytest
import yaml
from rdflib import Graph, Namespace, OWL, RDF, SKOS, URIRef

from test_delivery_mvp import CORE, DN, MODULE, PART, ROOT, contracts, example


def metadata(folder):
    return yaml.safe_load((folder / "module.yaml").read_text(encoding="utf-8-sig"))


def core_contracts():
    return {name: metadata(ROOT / "modules/core" / name) for name in CORE}


def test_ontology_and_shape_imports_pin_the_actual_core_editions():
    core = core_contracts()
    ontology = Graph().parse(MODULE / "ontology/conx-del.ttl")
    shapes = Graph().parse(MODULE / "shapes/conx-del-core.shacl.ttl")
    assert set(ontology.objects(None, OWL.imports)) == {
        URIRef(m["version_iri"]) for m in core.values()
    }
    assert set(shapes.objects(None, OWL.imports)) == {
        URIRef(m["shape_sets"]["core"]["version_iri"])
        for m in core.values() if "core" in m.get("shape_sets", {})
    }
    for dependency in metadata(MODULE)["dependencies"]:
        if dependency["relation"] == "imported":
            m = core[dependency["id"]]
            assert dependency["version_iri"] == m["version_iri"]
            assert dependency["tested_version"] == m["version"]


@pytest.mark.parametrize("path", sorted(
    p for directory in ("ontology", "shapes", "examples", "mappings")
    for p in (MODULE / directory).glob("*.ttl")
), ids=lambda p: p.name)
def test_all_delivery_core_term_references_exist_in_current_core(path):
    definitions = Graph()
    namespaces = []
    for name, m in core_contracts().items():
        definitions.parse(ROOT / "modules/core" / name / m["artifacts"]["ontology"])
        namespaces.append(m["namespace"])
    for triple in Graph().parse(path):
        for node in triple:
            if isinstance(node, URIRef) and str(node).startswith(tuple(namespaces)):
                assert (node, RDF.type, None) in definitions, (path, node)


@pytest.mark.parametrize("name", [
    "all-role-participations.ttl", "core-integration.ttl", "delivery-mvp.ttl",
    "LS Baresel.ttl", "LS MWS.ttl",
])
def test_examples_use_current_vocabulary_iris_and_authoritative_types(name):
    data = example(name)
    _, _, reference = contracts()
    current = "https://w3id.org/constructx/vocab/"
    obsolete = tuple("https://www.construct-x.org/vocab/" + name + "#"
                     for name in ("address-role", "participation-role", "contact-channel",
                                  "contact-purpose", "contact-usage", "document-type"))
    for triple in data:
        for term in triple:
            assert not str(term).startswith(obsolete), term
            if isinstance(term, URIRef) and str(term).startswith(current):
                assert (term, RDF.type, SKOS.Concept) in reference, term
    for subject in set(data.subjects()):
        if str(subject).startswith(current):
            assert set(data.triples((subject, None, None))) <= set(reference.triples((subject, None, None)))


def test_client_navigation_uses_the_current_commissioning_party_role():
    roles = Namespace("https://w3id.org/constructx/vocab/participation-role#")
    shapes = Graph().parse(MODULE / "shapes/conx-del-core.shacl.ttl")
    sh = Namespace("http://www.w3.org/ns/shacl#")
    assert roles.CommissioningPartyRole in set(shapes.objects(None, sh.hasValue))
    assert roles.ClientRole not in set(shapes.all_nodes())
    data = example("all-role-participations.ttl")
    for participation in data.objects(None, DN.hasClientParticipation):
        assert data.value(participation, PART.hasRole) == roles.CommissioningPartyRole


def test_gender_mapping_requires_evidenced_meaning_and_keeps_raw_fallback():
    mapping = json.loads((MODULE / "mappings/one-delivery-note-fields.json").read_text(encoding="utf-8"))
    rows = [r for r in mapping["rows"] if "conx-person:hasGenderClassification" in r["targets"]]
    assert len(rows) == 9
    for row in rows:
        assert "conx-del:hasReference" in row["targets"]
        assert "conx-del:referenceText" in row["targets"]
        assert "do not infer gender identity" in row["note"]
