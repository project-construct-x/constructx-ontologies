import json
import re

import pytest
from bs4 import BeautifulSoup
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, XSD
from rdflib.namespace import DCTERMS

from documentation_checks import rendered_document
from test_delivery_mvp import ADMS, DN, EX, MODULE, PART, check, contracts, example


SH = Namespace("http://www.w3.org/ns/shacl#")
DSH = Namespace("https://w3id.org/constructx/shapes/delivery/core#")
TYPES = ("LKW", "Anh\u00e4nger", "Schiff", "Bahn")


def means_fixture():
    data = Graph()
    data.add((EX.vehicle, RDF.type, DN.TransportMeans))
    return data


@pytest.mark.parametrize("name", (*TYPES, "Sonderfahrzeug"))
@pytest.mark.parametrize("typed", [False, True])
def test_transport_means_type_accepts_free_string_values(name, typed):
    data = means_fixture()
    value = Literal(name, datatype=XSD.string if typed else None)
    data.add((EX.vehicle, DN.transportMeansType, value))
    before = set(data)
    conforms, _, report = check(data)
    assert conforms, report
    assert set(data) == before


@pytest.mark.parametrize("variant", ["absent", "blank-means", "subclass", "multiple-means"])
def test_type_is_optional_and_belongs_to_each_transport_means(variant):
    data = means_fixture()
    if variant == "blank-means":
        node = BNode()
        data.add((node, RDF.type, DN.TransportMeans))
        data.add((node, DN.transportMeansType, Literal("LKW")))
    elif variant == "subclass":
        data.set((EX.vehicle, RDF.type, EX.SpecialMeans))
        data.add((EX.SpecialMeans, RDFS.subClassOf, DN.TransportMeans))
        data.add((EX.vehicle, DN.transportMeansType, Literal("LKW")))
    elif variant == "multiple-means":
        data.add((EX.stage, RDF.type, DN.TransportStage))
        for index, name in enumerate(TYPES):
            node = EX[f"means{index}"]
            data.add((node, RDF.type, DN.TransportMeans))
            data.add((node, DN.transportMeansType, Literal(name)))
            data.add((EX.stage, DN.hasTransportMeans, node))
    conforms, _, report = check(data)
    assert conforms, report


@pytest.mark.parametrize("invalid", [
    Literal(""), Literal(" \n\t"), Literal(1), Literal(True),
    Literal("LKW", lang="de"), Literal("LKW", datatype=XSD.normalizedString),
    EX.Truck, BNode("type"),
])
def test_type_rejects_non_string_empty_and_resource_values(invalid):
    data = means_fixture()
    data.add((EX.vehicle, DN.transportMeansType, invalid))
    conforms, report_graph, report = check(data)
    assert not conforms, report
    assert (None, SH.resultPath, DN.transportMeansType) in report_graph
    assert "DEL-MEANS-TYPE" in report


def test_multiple_types_on_one_means_are_rejected():
    data = means_fixture()
    for name in ("LKW", "Anh\u00e4nger"):
        data.add((EX.vehicle, DN.transportMeansType, Literal(name)))
    conforms, report_graph, report = check(data)
    assert not conforms, report
    assert (None, SH.sourceConstraintComponent, SH.MaxCountConstraintComponent) in report_graph


@pytest.mark.parametrize("owner_class", [None, DN.TransportStage, DN.Shipment,
                                        DN.Consignment, DN.Delivery, PART.Participation])
def test_type_requires_transport_means_without_inferred_domain(owner_class):
    data = Graph()
    if owner_class is not None:
        data.add((EX.owner, RDF.type, owner_class))
    data.add((EX.owner, DN.transportMeansType, Literal("LKW")))
    conforms, report_graph, report = check(data)
    assert not conforms, report
    results = report_graph.subjects(SH.sourceShape, DSH.transportMeansType)
    assert any((result, SH.sourceConstraintComponent, SH.ClassConstraintComponent)
               in report_graph for result in results), report


def test_annotations_and_shapes_describe_the_same_contract():
    ontology, shapes, _ = contracts()
    term, shape = DN.transportMeansType, DSH.transportMeansType
    assert (term, RDF.type, OWL.DatatypeProperty) in ontology
    assert (term, RDF.type, OWL.ObjectProperty) not in ontology
    assert set(ontology.objects(term, RDFS.domain)) == {DN.TransportMeans}
    assert set(ontology.objects(term, RDFS.range)) == {XSD.string}
    assert not list(ontology.objects(term, RDFS.subPropertyOf))
    assert not list(ontology.objects(term, DCTERMS.source))
    labels = {Literal("Transportmittelart", lang="de"), Literal("transport means type", lang="en")}
    assert set(ontology.objects(term, RDFS.label)) == labels
    assert set(shapes.objects(shape, SH.name)) == labels
    assert {comment.language for comment in ontology.objects(term, RDFS.comment)} == {"de", "en"}
    assert (shape, SH.targetSubjectsOf, term) in shapes
    assert (shape, SH["class"], DN.TransportMeans) in shapes
    constraint = next(shapes.objects(shape, SH.property))
    assert (constraint, SH.path, term) in shapes
    assert (constraint, SH.maxCount, Literal(1)) in shapes
    assert (constraint, SH.node, DSH.String) in shapes
    assert not list(shapes.objects(constraint, SH.minCount))
    assert not list(shapes.objects(constraint, SH["in"]))


def test_examples_keep_vehicle_trailer_and_driver_assignment_separate():
    data = example("all-role-participations.ttl")
    ex = Namespace("https://example.org/delivery-roles/")
    assert set(data.objects(ex.stage, DN.hasTransportMeans)) == {ex.vehicle, ex.trailer}
    assert data.value(ex.vehicle, DN.transportMeansType) == Literal("LKW")
    assert data.value(ex.trailer, DN.transportMeansType) == Literal("Anh\u00e4nger")
    assert data.value(ex.vehicle, ADMS.identifier) != data.value(ex.trailer, ADMS.identifier)
    assert set(data.objects(ex["driver-participation"], DN.hasAssignedTransportMeans)) == {ex.vehicle}
    assert not list(data.objects(ex.stage, DN.transportMeansType))
    assert example().value(EX.vehicle, DN.transportMeansType) == Literal("LKW")
    assert not list(example("LS Baresel.ttl").triples((None, DN.transportMeansType, None)))
    mws = example("LS MWS.ttl")
    mws_ex = Namespace("https://example.org/delivery-note/L61AA0045582/")
    assert list(mws.subject_objects(DN.transportMeansType)) == [(mws_ex.vehicle, Literal("LKW Sattel"))]


def test_documentation_covers_all_four_types_with_valid_turtle():
    text = (MODULE / "docs/03_concept-model.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```turtle\s*\n(.*?)```", text, re.DOTALL)
    covered = set()
    for block in blocks:
        if "del:transportMeansType" not in block:
            continue
        data = Graph().parse(data=block, format="turtle")
        covered.update(str(value) for value in data.objects(None, DN.transportMeansType))
        conforms, _, report = check(data)
        assert conforms, report
    assert covered == set(TYPES)
    catalogue = rendered_document(MODULE / "docs/05_term-catalog.md")
    rows = {}
    for row in catalogue.select("tr"):
        cells = [cell.get_text(strip=True) for cell in row.select("td")]
        if cells:
            rows[cells[0]] = set(cells[1:])
    assert {"Transportmittelart", "conx-del:TransportMeans", "xsd:string"} <= rows["conx-del:transportMeansType"]


def test_html_reference_and_graph_attach_type_to_means_not_stage():
    ontology, _, _ = contracts()
    soup = BeautifulSoup((MODULE / "docs/delivery.html").read_text(encoding="utf-8"), "html.parser")
    article = soup.find("article", id="transportMeansType")
    assert article is not None
    assert article.find("h3").get_text(strip=True) == "transport means type"
    assert "TransportMeans" in article.get_text() and "xsd:string" in article.get_text()
    for comment in ontology.objects(DN.transportMeansType, RDFS.comment):
        assert str(comment) in article.get_text(" ", strip=True)
    marker = "window.ontolensVisualization = "
    script = next(tag.get_text() for tag in soup.find_all("script") if marker in tag.get_text())
    graph, _ = json.JSONDecoder().raw_decode(script.split(marker, 1)[1].lstrip())
    edges = [edge["data"] for edge in graph["elements"]["edges"]]
    matches = [edge for edge in edges if edge.get("href") == "#transportMeansType" or any(
        prop.get("href") == "#transportMeansType" for prop in edge.get("properties", [])
    )]
    assert len(matches) == 1, matches
    assert matches[0]["edgeKind"] == "datatype-property"
    assert matches[0]["source"] == str(DN.TransportMeans)
    assert matches[0]["target"] == str(XSD.string)
