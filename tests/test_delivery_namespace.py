import json
import re
from pathlib import Path

import pytest
import yaml
from bs4 import BeautifulSoup
from rdflib import Graph, Namespace, OWL, RDF, URIRef


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/domain/delivery"
ONTOLOGY = "https://w3id.org/constructx/delivery"
SHAPES = "https://w3id.org/constructx/shapes/delivery/core"
LEGACY = re.compile(r"https://www\.construct-x\.org/(?:ontology|shapes)/delivery(?![A-Za-z0-9_-])")
VANN = Namespace("http://purl.org/vocab/vann/")
DATA_FILES = sorted(
    path for folder in ("ontology", "shapes", "examples", "mappings")
    for path in (MODULE / folder).glob("*.ttl")
) + [ROOT / "datasets/reference/vocabularies/delivery-feature/delivery-feature.ttl"]


def test_module_and_shape_graph_identifiers_use_the_same_w3id_contract():
    metadata = yaml.safe_load((MODULE / "module.yaml").read_text(encoding="utf-8-sig"))
    assert metadata["ontology_iri"] == ONTOLOGY
    assert metadata["namespace"] == ONTOLOGY + "#"
    assert metadata["preferred_namespace_prefix"] == "conx-del"
    ontology = Graph().parse(MODULE / metadata["artifacts"]["ontology"])
    assert set(ontology.subjects(RDF.type, OWL.Ontology)) == {URIRef(ONTOLOGY)}
    assert set(ontology.objects(URIRef(ONTOLOGY), OWL.versionIRI)) == {
        URIRef(metadata["version_iri"])
    }
    assert metadata["version_iri"] == f'{ONTOLOGY}/{metadata["version"]}'
    assert str(ontology.value(URIRef(ONTOLOGY), OWL.versionInfo)) == metadata["version"]
    assert str(ontology.value(URIRef(ONTOLOGY), VANN.preferredNamespaceUri)) == ONTOLOGY + "#"
    shape_set = metadata["shape_sets"]["core"]
    assert shape_set["graph_iri"] == SHAPES
    assert shape_set["namespace"] == SHAPES + "#"
    assert shape_set["version_iri"] == f'{SHAPES}/{shape_set["version"]}'
    graph = Graph().parse(MODULE / shape_set["artifact"])
    assert set(graph.subjects(RDF.type, OWL.Ontology)) == {URIRef(SHAPES)}
    assert str(graph.value(URIRef(SHAPES), OWL.versionIRI)) == shape_set["version_iri"]
    assert str(graph.value(URIRef(SHAPES), OWL.versionInfo)) == shape_set["version"]


@pytest.mark.parametrize("path", DATA_FILES, ids=lambda path: path.name)
def test_active_rdf_and_embedded_queries_do_not_use_the_old_delivery_namespace(path):
    text = path.read_text(encoding="utf-8-sig")
    assert not LEGACY.search(text), path
    graph = Graph().parse(data=text, format="turtle")
    assert URIRef(ONTOLOGY + "#") in dict(graph.namespaces()).values(), path


@pytest.mark.parametrize("name", ["one-delivery-note-fields.json", "lieferschein-1630516.json"])
def test_json_mapping_targets_use_the_current_namespace(name):
    text = (MODULE / "mappings" / name).read_text(encoding="utf-8-sig")
    assert json.loads(text)
    assert ONTOLOGY + "#" in text
    assert not LEGACY.search(text)


def test_documentation_code_blocks_use_current_delivery_terms():
    for path in (MODULE / "docs").rglob("*.md"):
        text = path.read_text(encoding="utf-8-sig")
        for block in re.findall(r"```turtle\s*\n(.*?)```", text, re.DOTALL):
            assert not LEGACY.search(block), path


def test_generated_html_and_download_use_w3id_without_changing_term_names():
    text = (MODULE / "docs/delivery.html").read_text(encoding="utf-8-sig")
    assert not LEGACY.search(text)
    assert ONTOLOGY + "/0.9.0" in text
    soup = BeautifulSoup(text, "html.parser")
    for term in ("Delivery", "Item", "Shipment", "Consignment", "TransportStage", "transportsItem"):
        article = soup.find("article", id=term)
        assert article is not None, term
        assert ONTOLOGY + "#" + term in article.get_text(), term
    from rdflib.compare import isomorphic

    assert isomorphic(Graph().parse(MODULE / "ontology/conx-del.ttl"),
                      Graph().parse(MODULE / "docs/downloads/conx-del.ttl"))


def test_historical_delivery_note_reference_is_not_a_namespace_migration_target():
    graph = Graph().parse(MODULE / "ontology/conx-del.ttl")
    assert URIRef("https://www.construct-x.org/ontology/delivery-note/0.4.1") in set(graph.all_nodes())
