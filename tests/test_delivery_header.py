"""Delivery identity and actual dates remain distinct from document metadata."""
import json

import pytest
from owlrl import DeductiveClosure, OWLRL_Semantics
from pyshacl import validate
from rdflib import BNode, Graph, Literal, OWL, RDF, RDFS, SKOS, XSD
from rdflib.namespace import DCTERMS

from test_delivery_mvp import ADMS, DN, DOC, EX, MODULE, check, contracts, example, mvp_fixture


@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("blank", [False, True])
def test_header_supports_identifiers_and_literals(inference, blank):
    data = example("minimal.ttl")
    delivery = next(data.subjects(RDF.type, DN.Delivery))
    for prop, value in ((DN.hasDeliveryId, "uuid-001"), (DN.hasDeliveryNumber, "000123")):
        identifier = BNode() if blank else EX[str(prop).split("#")[-1]]
        data.add((delivery, prop, identifier))
        data.add((identifier, RDF.type, ADMS.Identifier))
        data.add((identifier, SKOS.notation, Literal(value)))
    for prop, value, datatype in (
        (DN.deliveryType, "Abholung", XSD.string),
        (DN.deliveryStatus, "erfolgt", XSD.string),
        (DN.deliveryDate, "2026-10-27", XSD.date),
        (DN.deliveryWindowStart, "2026-10-27T10:00:00+01:00", XSD.dateTime),
        (DN.deliveryWindowEnd, "2026-10-27T12:00:00+01:00", XSD.dateTime),
    ):
        data.add((delivery, prop, Literal(value, datatype=datatype)))
    ontology, shapes, reference = contracts()
    conforms, _, report = validate(data + reference, ont_graph=ontology, shacl_graph=shapes,
                                  inference=inference, do_owl_imports=False)
    assert conforms, report


@pytest.mark.parametrize("prop,invalid", [
    (DN.deliveryDate, Literal("2026-10-27")),
    (DN.deliveryDate, Literal("2026-02-30", datatype=XSD.date, normalize=False)),
    (DN.deliveryDate, Literal("2026-10-27T10:00:00", datatype=XSD.dateTime)),
    (DN.deliveryStatus, EX.completed), (DN.deliveryType, EX.bulk),
    (DN.deliveryStatus, Literal(" ")), (DN.deliveryType, Literal(1)),
    (DN.deliveryType, Literal("Abholung", lang="de")),
    (DN.deliveryWindowStart, Literal("2026-10-27", datatype=XSD.date)),
])
def test_wrong_header_datatypes_are_rejected(prop, invalid):
    data = mvp_fixture()
    data.add((EX.delivery, prop, invalid))
    assert not check(data)[0]


@pytest.mark.parametrize("prop", [DN.hasDeliveryId, DN.hasDeliveryNumber])
@pytest.mark.parametrize("defect", ["literal", "untyped", "no-notation", "two-notations",
                                     "numeric-agency", "two-identifiers", "document-owner"])
def test_identifier_contract(prop, defect):
    data = mvp_fixture()
    data.add((EX.delivery, prop, EX.identifier))
    data.add((EX.identifier, RDF.type, ADMS.Identifier))
    data.add((EX.identifier, SKOS.notation, Literal("001")))
    if defect == "literal":
        data.set((EX.delivery, prop, Literal("001")))
    elif defect == "untyped":
        data.remove((EX.identifier, RDF.type, None))
    elif defect == "no-notation":
        data.remove((EX.identifier, SKOS.notation, None))
    elif defect == "two-notations":
        data.add((EX.identifier, SKOS.notation, Literal("002")))
    elif defect == "numeric-agency":
        data.add((EX.identifier, ADMS.schemaAgency, Literal(123)))
    elif defect == "two-identifiers":
        data.add((EX.delivery, prop, EX.identifier2))
        data.add((EX.identifier2, RDF.type, ADMS.Identifier))
        data.add((EX.identifier2, SKOS.notation, Literal("002")))
    else:
        data.remove((EX.delivery, prop, EX.identifier))
        data.add((EX.note, prop, EX.identifier))
    assert not check(data)[0]


@pytest.mark.parametrize("start,end,valid", [
    (None, None, True), ("10:00:00", None, False), (None, "12:00:00", False),
    ("10:00:00", "12:00:00", True), ("10:00:00", "10:00:00", True),
    ("12:00:00", "10:00:00", False),
])
def test_delivery_window_is_optional_paired_and_ordered(start, end, valid):
    data = mvp_fixture()
    for prop, value in ((DN.deliveryWindowStart, start), (DN.deliveryWindowEnd, end)):
        if value:
            data.add((EX.delivery, prop, Literal("2026-10-27T" + value, datatype=XSD.dateTime)))
    conforms, _, report = check(data)
    assert conforms == valid, report


@pytest.mark.parametrize("prop,datatype,value", [
    (DN.deliveryType, XSD.string, "Abholung"), (DN.deliveryStatus, XSD.string, "geplant"),
    (DN.deliveryDate, XSD.date, "2026-10-27"),
])
def test_single_header_values_belong_to_delivery_not_shipment(prop, datatype, value):
    data = mvp_fixture()
    data.add((EX.shipment, prop, Literal(value, datatype=datatype)))
    assert not check(data)[0]
    data.remove((EX.shipment, prop, None))
    data.add((EX.delivery, prop, Literal(value, datatype=datatype)))
    other = "2026-10-28" if datatype == XSD.date else "anderer Wert"
    data.add((EX.delivery, prop, Literal(other, datatype=datatype)))
    assert not check(data)[0]


@pytest.mark.parametrize("defect", ["foreign-item", "two-shipments", "shared-shipment",
                                     "untyped-item", "document-as-delivery"])
def test_delivery_item_shipment_consistency(defect):
    data = mvp_fixture()
    data.add((EX.otherDelivery, RDF.type, DN.Delivery))
    data.add((EX.otherDelivery, DN.hasItem, EX.otherItem))
    data.add((EX.otherItem, RDF.type, DN.Item))
    if defect == "foreign-item":
        data.add((EX.shipment, DN.transportsItem, EX.otherItem))
    elif defect == "two-shipments":
        data.add((EX.otherShipment, RDF.type, DN.Shipment))
        data.add((EX.delivery, DN.hasShipment, EX.otherShipment))
        data.add((EX.otherShipment, DN.transportsItem, EX.item1))
    elif defect == "shared-shipment":
        data.add((EX.otherDelivery, DN.hasShipment, EX.shipment))
    elif defect == "untyped-item":
        data.add((EX.shipment, DN.transportsItem, EX.untyped))
    else:
        data.add((EX.delivery, RDF.type, DOC.Document))
    assert not check(data)[0]


def test_split_shipments_use_separate_items():
    data = mvp_fixture()
    data.remove((EX.shipment, DN.transportsItem, EX.item2))
    data.add((EX.delivery, DN.hasShipment, EX.secondShipment))
    data.add((EX.secondShipment, RDF.type, DN.Shipment))
    data.add((EX.secondShipment, DN.transportsItem, EX.item2))
    conforms, _, report = check(data)
    assert conforms, report


def test_document_identity_and_source_provenance_are_not_reinterpreted():
    graph = Graph().parse(MODULE / "ontology/conx-del.ttl")
    for term in ("DeliveryNote", "DeliveryNoteLine", "hasLine", "hasDeliveryNoteNumber"):
        assert not list(graph.predicate_objects(DN[term]))
    for prop in (DN.hasDeliveryId, DN.hasDeliveryNumber):
        assert (prop, RDFS.subPropertyOf, ADMS.identifier) in graph
    for prop in (DN.issueDate, DN.issueTime, DN.hasIssuerParticipation):
        assert (prop, RDFS.domain, DOC.Document) in graph
    data = mvp_fixture()
    data.add((EX.delivery, DN.deliveryStatus, Literal("erfolgt")))
    inferred = data + graph
    DeductiveClosure(OWLRL_Semantics).expand(inferred)
    assert not list(inferred.objects(EX.delivery, DN.deliveryDate))
    assert not list(inferred.objects(EX.delivery, DN.hasDeliveryNumber))
    assert (EX.delivery, RDF.type, DOC.Document) not in inferred
    mapping = json.loads((MODULE / "mappings/one-delivery-note-fields.json").read_text(encoding="utf-8"))
    rows = {row["row"]: row for row in mapping["rows"]}
    assert rows[8]["targets"][0] == "adms:identifier"
    assert rows[11]["owner"] == "Document"
    assert rows[11]["cells"][4] == "/*Advice/cbc:IssueDate"
    assert not list(graph.objects(DN.deliveryDate, DCTERMS.source))
