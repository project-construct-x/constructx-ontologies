"""The active Delivery contract has no aliases for the seven renamed properties."""

import json
import re
from pathlib import Path

import pytest
from rdflib import Graph, Namespace, OWL, RDF, SH, URIRef


MODULE = Path(__file__).resolve().parents[1] / "modules/domain/delivery"
DEL = Namespace("https://w3id.org/constructx/delivery#")
DSH = Namespace("https://w3id.org/constructx/shapes/delivery/core#")
RENAMES = {
    "deliveredQuantity": "hasDeliveredQuantity",
    "packQuantity": "hasPackQuantity",
    "netWeight": "hasNetWeight",
    "grossWeight": "hasGrossWeight",
    "tareWeight": "hasTareWeight",
    "referenceIssuer": "hasReferenceIssuer",
    "referenceTarget": "hasReferenceTarget",
}
OLD_NAME = re.compile(r"\b(?:" + "|".join(RENAMES) + r")\b")
RDF_FILES = sorted(
    path for folder in ("ontology", "shapes", "examples", "mappings", "docs/downloads")
    for path in (MODULE / folder).glob("*.ttl")
)


@pytest.mark.parametrize("path", RDF_FILES, ids=lambda path: str(path.relative_to(MODULE)))
def test_active_rdf_and_embedded_queries_contain_no_removed_property_names(path):
    text = path.read_text(encoding="utf-8-sig")
    graph = Graph().parse(data=text, format="turtle")
    removed = {namespace[name] for namespace in (DEL, DSH) for name in RENAMES}
    assert not removed.intersection(graph.all_nodes()), path
    assert not OLD_NAME.search(text), path


@pytest.mark.parametrize("old,new", RENAMES.items())
def test_each_new_property_has_one_current_shape_and_no_legacy_alias(old, new):
    ontology = Graph().parse(MODULE / "ontology/conx-del.ttl")
    shapes = Graph().parse(MODULE / "shapes/conx-del-core.shacl.ttl")
    assert (DEL[new], RDF.type, OWL.ObjectProperty) in ontology
    assert DEL[old] not in set(ontology.all_nodes())
    assert set(shapes.subjects(SH.targetSubjectsOf, DEL[new])) == {DSH[new]}
    assert any(shapes.triples((None, SH.path, DEL[new])))
    assert DSH[old] not in set(shapes.all_nodes())
    assert not list(ontology.triples((DEL[new], OWL.equivalentProperty, None)))
    assert not list(ontology.triples((None, OWL.equivalentProperty, DEL[new])))


@pytest.mark.parametrize("path", sorted((MODULE / "mappings").glob("*.json")),
                         ids=lambda path: path.name)
def test_mapping_targets_and_explanations_do_not_use_removed_names(path):
    def check(value, key=None):
        if key in {"cells", "source_iri", "xml_mapping", "columns"}:
            return
        if isinstance(value, dict):
            for name, item in value.items():
                check(item, name)
        elif isinstance(value, list):
            for item in value:
                check(item)
        elif isinstance(value, str):
            assert not OLD_NAME.search(value), (path, key, value)

    check(json.loads(path.read_text(encoding="utf-8")))


def test_all_seven_mapping_targets_retain_source_annotations():
    source = URIRef("http://purl.org/dc/terms/source")
    ontology = Graph().parse(MODULE / "ontology/conx-del.ttl")
    mapping = Graph().parse(MODULE / "mappings/one-delivery-note-fields.ttl")
    rows = json.loads((MODULE / "mappings/one-delivery-note-fields.json").read_text(encoding="utf-8"))["rows"]
    for new in RENAMES.values():
        term = DEL[new]
        expected = {URIRef(row["source_iri"]) for row in rows if f"conx-del:{new}" in row["targets"]}
        assert expected, new
        assert set(ontology.objects(term, source)) <= expected, new
        assert set(mapping.objects(term, source)) == expected, new


def test_current_documentation_examples_and_diagrams_have_no_removed_names():
    for path in (MODULE / "docs").rglob("*.md"):
        if re.match(r"(?:14|15|16|17)_", path.name):
            continue
        assert not OLD_NAME.search(path.read_text(encoding="utf-8")), path


def test_generated_html_has_only_current_property_anchors_and_iris():
    from bs4 import BeautifulSoup

    text = (MODULE / "docs/delivery.html").read_text(encoding="utf-8")
    html = BeautifulSoup(text, "html.parser")
    assert not OLD_NAME.search(text)
    for old, new in RENAMES.items():
        assert html.find("article", id=old) is None
        article = html.find("article", id=new)
        assert article is not None, new
        assert str(DEL[new]) in article.get_text(), new
