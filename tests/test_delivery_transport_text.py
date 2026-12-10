import json
import re

import pytest
from bs4 import BeautifulSoup
from owlrl import DeductiveClosure, OWLRL_Semantics
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, XSD
from rdflib.namespace import DCTERMS

from documentation_checks import rendered_document
from test_delivery_mvp import DN, EX, MODULE, PART, SCHEMA, check, contracts, example


SH = Namespace("http://www.w3.org/ns/shacl#")
DSH = Namespace("https://w3id.org/constructx/shapes/delivery/core#")
FIELDS = {
    "travelTime": ("Fahrzeit", "travel time", "ca. 45 min"),
    "distance": ("Distanz", "distance", "32 km"),
    "transportCycle": ("Umlauf", "transport cycle", "Umlauf 003"),
    "route": ("Route", "route", "Werk - Baustelle \u00fcber B1"),
    "transportStatus": ("Transportstatus", "transport status", "unterwegs"),
}


def stage_fixture():
    data = Graph()
    data.add((EX.stage, RDF.type, DN.TransportStage))
    return data


@pytest.mark.parametrize("name", FIELDS)
@pytest.mark.parametrize("typed", [False, True])
def test_each_transport_text_accepts_plain_and_typed_strings(name, typed):
    data = stage_fixture()
    value = Literal(FIELDS[name][2], datatype=XSD.string if typed else None)
    data.add((EX.stage, DN[name], value))
    before = set(data)
    conforms, _, report = check(data)
    assert conforms, report
    assert set(data) == before


@pytest.mark.parametrize("variant", ["absent", "all", "blank-stage", "subclass", "separate-stages"])
def test_transport_texts_are_optional_and_scoped_to_each_stage(variant):
    data = stage_fixture()
    stage = EX.stage
    if variant == "blank-stage":
        data.remove((EX.stage, None, None))
        stage = BNode()
        data.add((stage, RDF.type, DN.TransportStage))
    elif variant == "subclass":
        data.set((stage, RDF.type, EX.SpecialStage))
        data.add((EX.SpecialStage, RDFS.subClassOf, DN.TransportStage))
    if variant != "absent":
        for name, (_, _, text) in FIELDS.items():
            data.add((stage, DN[name], Literal(text)))
    if variant == "separate-stages":
        data.add((EX.other_stage, RDF.type, DN.TransportStage))
        for name in FIELDS:
            data.add((EX.other_stage, DN[name], Literal("other stage text")))
    conforms, _, report = check(data)
    assert conforms, report


@pytest.mark.parametrize("name", FIELDS)
@pytest.mark.parametrize("invalid", [
    Literal(""), Literal(" \n\t"), Literal(32), Literal("32.5", datatype=XSD.decimal),
    Literal(True), Literal("PT45M", datatype=XSD.duration), Literal("Text", lang="de"),
    Literal("Text", datatype=XSD.normalizedString), EX.resource, BNode("text-value"),
])
def test_non_string_empty_and_resource_values_are_rejected(name, invalid):
    data = stage_fixture()
    data.add((EX.stage, DN[name], invalid))
    conforms, report_graph, report = check(data)
    assert not conforms, report
    assert (None, SH.resultPath, DN[name]) in report_graph
    assert "DEL-STAGE-TEXT" in report


@pytest.mark.parametrize("name", FIELDS)
def test_multiple_text_values_are_rejected(name):
    data = stage_fixture()
    data.add((EX.stage, DN[name], Literal("first")))
    data.add((EX.stage, DN[name], Literal("second")))
    conforms, report_graph, report = check(data)
    assert not conforms, report
    assert (None, SH.sourceConstraintComponent, SH.MaxCountConstraintComponent) in report_graph


@pytest.mark.parametrize("name", FIELDS)
@pytest.mark.parametrize("owner_class", [None, DN.Shipment, DN.Consignment,
                                        DN.TransportMeans, PART.Participation, DN.Delivery])
def test_transport_text_requires_stage_without_domain_inference(name, owner_class):
    data = Graph()
    if owner_class is not None:
        data.add((EX.owner, RDF.type, owner_class))
    data.add((EX.owner, DN[name], Literal("text")))
    conforms, report_graph, report = check(data)
    assert not conforms, report
    results = set(report_graph.subjects(SH.sourceShape, DSH[name]))
    assert any((result, SH.sourceConstraintComponent, SH.ClassConstraintComponent)
               in report_graph for result in results), report


def test_text_is_preserved_without_interpreting_units_cycles_or_planning():
    data = stage_fixture()
    values = {"travelTime": "geplant: ca. 45 min; Ist: 50 min", "distance": "32,5 km",
              "transportCycle": "003", "route": "Werk - Zwischenlager - Baustelle"}
    for name, value in values.items():
        data.add((EX.stage, DN[name], Literal(value)))
    conforms, _, report = check(data)
    assert conforms, report
    assert all(str(data.value(EX.stage, DN[name])) == value for name, value in values.items())
    assert not list(data.subjects(RDF.type, SCHEMA.QuantitativeValue))


@pytest.mark.parametrize("status", ["geplant", "unterwegs", "abgeschlossen", "Sonderfreigabe ausstehend"])
def test_transport_status_is_free_text_without_a_fixed_vocabulary(status):
    data = stage_fixture()
    data.add((EX.stage, DN.transportStatus, Literal(status)))
    conforms, _, report = check(data)
    assert conforms, report


def test_transport_and_delivery_status_are_independent():
    data = example()
    data.set((EX.stage1, DN.transportStatus, Literal("abgeschlossen")))
    data.add((EX.stage2, DN.transportStatus, Literal("geplant")))
    data.add((EX.delivery, DN.deliveryStatus, Literal("teilweise geliefert")))
    conforms, _, report = check(data)
    assert conforms, report
    ontology, _, _ = contracts()
    inferred = data + ontology
    DeductiveClosure(OWLRL_Semantics).expand(inferred)
    assert set(inferred.objects(EX.stage1, DN.transportStatus)) == {Literal("abgeschlossen")}
    assert set(inferred.objects(EX.stage2, DN.transportStatus)) == {Literal("geplant")}
    assert set(inferred.objects(EX.delivery, DN.deliveryStatus)) == {Literal("teilweise geliefert")}
    assert not list(inferred.objects(EX.delivery, DN.transportStatus))
    assert not list(inferred.objects(EX.stage1, DN.deliveryStatus))
    assert not list(inferred.triples((None, DN.deliveryDate, None)))


def test_completed_stage_does_not_require_or_create_delivery_status():
    data = example()
    data.set((EX.stage1, DN.transportStatus, Literal("abgeschlossen")))
    assert not list(data.objects(EX.delivery, DN.deliveryStatus))
    conforms, _, report = check(data)
    assert conforms, report
    ontology, _, _ = contracts()
    inferred = data + ontology
    DeductiveClosure(OWLRL_Semantics).expand(inferred)
    assert not list(inferred.triples((None, DN.deliveryStatus, None)))
    assert not list(inferred.triples((None, DN.deliveryDate, None)))


def test_transport_texts_have_consistent_annotations_and_shapes():
    ontology, shapes, _ = contracts()
    catalogue = rendered_document(MODULE / "docs/05_term-catalog.md")
    rows = {}
    for row in catalogue.select("tr"):
        cells = [cell.get_text(strip=True) for cell in row.select("td")]
        if cells:
            rows[cells[0]] = set(cells[1:])
    for name, (de, en, _) in FIELDS.items():
        term, shape = DN[name], DSH[name]
        assert (term, RDF.type, OWL.DatatypeProperty) in ontology
        assert (term, RDF.type, OWL.ObjectProperty) not in ontology
        assert set(ontology.objects(term, RDFS.domain)) == {DN.TransportStage}
        assert set(ontology.objects(term, RDFS.range)) == {XSD.string}
        assert not list(ontology.objects(term, DCTERMS.source))
        labels = {Literal(de, lang="de"), Literal(en, lang="en")}
        assert set(ontology.objects(term, RDFS.label)) == labels
        assert set(shapes.objects(shape, SH.name)) == labels
        assert {value.language for value in ontology.objects(term, RDFS.comment)} == {"de", "en"}
        assert all("TransportStage" in str(value) for value in ontology.objects(term, RDFS.comment))
        assert (shape, SH.targetSubjectsOf, term) in shapes
        assert (shape, SH["class"], DN.TransportStage) in shapes
        constraint = next(shapes.objects(shape, SH.property))
        assert (constraint, SH.path, term) in shapes
        assert (constraint, SH.node, DSH.String) in shapes
        assert (constraint, SH.maxCount, Literal(1)) in shapes
        assert not list(shapes.objects(constraint, SH.minCount))
        assert {de, "conx-del:TransportStage", "xsd:string"} <= rows[f"conx-del:{name}"]


def test_synthetic_examples_cover_texts_and_real_examples_do_not_invent_values():
    role_data = example("all-role-participations.ttl")
    stage = Namespace("https://example.org/delivery-roles/").stage
    for name, (_, _, value) in FIELDS.items():
        assert set(role_data.objects(stage, DN[name])) == {Literal(value)}
    mvp = example()
    for name in FIELDS:
        assert len(list(mvp.objects(EX.stage1, DN[name]))) == 1
        assert not list(mvp.objects(EX.stage2, DN[name]))
    for filename in ("LS MWS.ttl", "LS Baresel.ttl"):
        data = example(filename)
        assert not any(list(data.triples((None, DN[name], None))) for name in FIELDS)


def test_documented_transport_example_validates():
    text = (MODULE / "docs/03_concept-model.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```turtle\s*\n(.*?)```", text, re.DOTALL)
    transport_blocks = [block for block in blocks if "del:transportCycle" in block]
    assert transport_blocks
    for block in transport_blocks:
        data = Graph().parse(data=block, format="turtle")
        assert all(list(data.triples((None, DN[name], None))) for name in FIELDS)
        conforms, _, report = check(data)
        assert conforms, report


def test_html_reference_and_graph_include_all_transport_texts():
    ontology, _, _ = contracts()
    soup = BeautifulSoup((MODULE / "docs/delivery.html").read_text(encoding="utf-8"), "html.parser")
    marker = "window.ontolensVisualization = "
    script = next(tag.get_text() for tag in soup.find_all("script") if marker in tag.get_text())
    graph, _ = json.JSONDecoder().raw_decode(script.split(marker, 1)[1].lstrip())
    edges = [edge["data"] for edge in graph["elements"]["edges"]]
    for name, (_, en, _) in FIELDS.items():
        article = soup.find("article", id=name)
        assert article is not None, name
        assert article.find("h3").get_text(strip=True) == en
        assert "TransportStage" in article.get_text()
        assert "xsd:string" in article.get_text()
        for comment in ontology.objects(DN[name], RDFS.comment):
            assert str(comment) in article.get_text(" ", strip=True)
        # OntoLens groups datatype properties sharing a domain and range.
        matches = [edge for edge in edges if any(
            prop.get("href") == f"#{name}" for prop in edge.get("properties", [])
        )]
        assert len(matches) == 1, (name, matches)
        assert matches[0]["edgeKind"] == "datatype-property"
        assert matches[0]["source"] == str(DN.TransportStage)
        assert matches[0]["target"] == str(XSD.string)
        assert {prop["href"] for prop in matches[0]["properties"]} == {f"#{field}" for field in FIELDS}
        assert next(prop["title"] for prop in matches[0]["properties"]
                    if prop["href"] == f"#{name}") == en
