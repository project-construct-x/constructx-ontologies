"""Coverage of the user-supplied delivery note, including local VSO extensions."""

import json
from datetime import date, time
from decimal import Decimal

import pytest
from pyshacl import validate
from rdflib import BNode, Graph, Literal, RDF, SKOS, URIRef, XSD

from test_delivery_mvp import MODULE, QUDT, UNIT, contracts


MAPPING = json.loads((MODULE / "mappings/lieferschein-1630516.json").read_text(encoding="utf-8"))
SOURCE = json.loads((MODULE / "examples/LS Baresel.json").read_text(encoding="utf-8"),
                    parse_float=Decimal)
DATA = Graph().parse(MODULE / "examples/LS Baresel.ttl")
UNIT_FIELDS = {
    "verwiegung.brutto.einheit", "verwiegung.tara.einheit",
    "verwiegung.netto.einheit", "mengenfluss.einheit",
}


def iri(curie):
    prefix, local = curie.split(":", 1)
    return URIRef(MAPPING["namespaces"][prefix] + local)


def leaves(value, path=""):
    if isinstance(value, dict):
        for key, item in value.items():
            yield from leaves(item, f"{path}.{key}".lstrip("."))
    else:
        yield path, value


def test_every_source_field_is_accounted_for_exactly_once():
    fields = [entry["field"] for entry in MAPPING["fields"]]
    assert len(fields) == len(set(fields)) == 50
    assert set(fields) == dict(leaves(SOURCE)).keys()
    assert sum(value is None for _, value in leaves(SOURCE)) == 3


@pytest.mark.parametrize("entry", MAPPING["fields"], ids=lambda entry: entry["field"])
def test_source_value_is_preserved_at_documented_target(entry):
    value = dict(leaves(SOURCE))[entry["field"]]
    if entry["transform"] == "omit-null":
        assert value is None
        assert entry["subject"] is entry["predicate"] is None
        assert entry["status"] == "nicht-angegeben"
        return
    if entry["field"] in UNIT_FIELDS:
        assert value == "t"
        assert entry["predicate"] == "qudt:hasUnit"
        assert entry["transform"] == "tonne-iri"
        assert list(DATA.objects(iri(entry["subject"]), iri(entry["predicate"]))) == [UNIT.TONNE]
        assert not list(DATA.objects(iri(entry["subject"]), iri("schema:unitText")))
        return
    terms = list(DATA.objects(iri(entry["subject"]), iri(entry["predicate"])))
    assert terms and all(isinstance(term, Literal) for term in terms)
    if entry["transform"] == "street-with-house-number":
        number = DATA.value(iri(entry["subject"]), iri("addr:houseNumber"))
        assert f"{terms[0]} {number}" == value
    elif entry["transform"] == "minute-time":
        assert terms == [Literal(time.fromisoformat(value), datatype=XSD.time)]
    elif entry["transform"] == "date":
        assert terms == [Literal(date.fromisoformat(value), datatype=XSD.date)]
    elif entry["transform"] == "decimal":
        assert terms == [Literal(value, datatype=XSD.decimal)]
    elif entry["transform"] == "boolean":
        assert type(value) is bool
        assert terms == [Literal(value, datatype=XSD.boolean)]
    else:
        assert value in [str(term) for term in terms]


@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_example_validates_without_loading_extra_reference_data(inference):
    ontology, shapes, _ = contracts()
    assert (UNIT.TONNE, RDF.type, QUDT.Unit) in DATA
    before = (MODULE / "examples/LS Baresel.ttl").read_bytes()
    conforms, _, report = validate(DATA, ont_graph=ontology, shacl_graph=shapes,
                                  inference=inference, do_owl_imports=False)
    assert conforms, report
    assert (MODULE / "examples/LS Baresel.ttl").read_bytes() == before


def test_reused_vocabulary_excerpts_match_authoritative_data():
    _, _, reference = contracts()
    concepts = {s for s in DATA.subjects(RDF.type, SKOS.Concept)
                if str(s).startswith(("https://www.construct-x.org/vocab/",
                                      "https://w3id.org/constructx/vocab/"))}
    assert len(concepts) == 8
    for concept in concepts:
        assert set(DATA.triples((concept, None, None))) <= set(reference.triples((concept, None, None)))


def test_all_instances_are_named_connected_and_listed_in_report():
    subjects = set(DATA.subjects())
    assert len(subjects) == 80
    assert not any(isinstance(node, BNode) for triple in DATA for node in triple)
    report = (MODULE / "docs/13_example-1630516.md").read_text(encoding="utf-8")
    reachable = {iri("ex:delivery")}
    while True:
        found = set(reachable)
        for subject, predicate, obj in DATA:
            if predicate != RDF.type and obj in subjects:
                if subject in reachable:
                    found.add(obj)
        if found == reachable:
            break
        reachable = found
    assert reachable == subjects
    for subject in subjects:
        assert list(DATA.objects(subject, RDF.type))
        # ef is a sub-namespace of ex, so resolve the most specific prefix first.
        prefix, namespace = max(((p, n) for p, n in MAPPING["namespaces"].items()
                                 if str(subject).startswith(n)), key=lambda pair: len(pair[1]))
        curie = prefix + ":" + str(subject)[len(namespace):]
        assert f"| `{curie}` |" in report, curie


def test_all_extensions_have_explicit_local_definitions_and_owners():
    expected = {
        "material-group": ("item", "material-group"),
        "material-flow": ("shipment", "material-flow"),
        "weigher-assignment": ("weighing", "weigher"),
        "weigher-signature": ("note", "weigher-signature"),
        "driver-signature": ("note", "driver-signature"),
        "recipient-signature": ("note", "recipient-signature"),
        "driver-name-readable": ("note", "driver-name-readable"),
        "recipient-name-readable": ("note", "recipient-name-readable"),
    }
    assert set(DATA.subjects(RDF.type, iri("vso:AssignedProperty"))) == {iri("ex:" + key) for key in expected}
    for assignment, (owner, feature) in expected.items():
        node, concept = iri("ex:" + assignment), iri("ef:" + feature)
        assert list(DATA.subjects(iri("vso:hasProperty"), node)) == [iri("ex:" + owner)]
        assert DATA.value(node, iri("vso:hasPropertyReference")) == concept
        assert (concept, RDF.type, SKOS.Concept) in DATA
        assert (concept, SKOS.inScheme, iri("ef:scheme")) in DATA
        assert DATA.value(concept, SKOS.prefLabel)
    assert DATA.value(iri("ex:weigher-value"), iri("schema:value")) == iri("ex:weigher")


def test_party_roles_numbers_and_addresses_are_contextual():
    for participation, participant, role, context in [
        ("supplier", "baresel", "part-role:SupplierRole", "delivery"),
        ("buyer", "eurovia", "role:BuyerRole", "delivery"),
        ("carrier", "baisch", "role:CarrierRole", "shipment"),
    ]:
        node = iri("ex:" + participation)
        assert DATA.value(node, iri("part:hasParticipant")) == iri("ex:" + participant)
        assert DATA.value(node, iri("part:hasRole")) == iri(role)
        assert DATA.value(node, iri("part:hasContext")) == iri("ex:" + context)
    for participation, reference, kind in [
        ("buyer", "customer-reference", "Kundennummer"),
        ("carrier", "carrier-reference", "Speditionsnummer"),
    ]:
        assert DATA.value(iri("ex:" + participation), iri("dn:hasAccountingReference")) == iri("ex:" + reference)
        assert str(DATA.value(iri("ex:" + reference), iri("dn:referenceKind"))) == kind
    assert not list(DATA.triples((None, iri("dn:hasReferenceIssuer"), None)))
    assert not list(DATA.objects(iri("ex:eurovia"), iri("adms:identifier")))
    for participant in ("supplier", "buyer"):
        assignment = DATA.value(iri("ex:" + participant), iri("addr:hasLocationAssignment"))
        assert DATA.value(assignment, iri("addr:hasAssignedAddress")) == iri("ex:" + participant + "-address")
    assert DATA.value(iri("ex:branch"), iri("org:unitOf")) == iri("ex:eurovia")
    assert DATA.value(iri("ex:business-unit"), iri("org:unitOf")) == iri("ex:baresel")


def test_weighing_is_consistent_and_distinct_from_delivered_quantity():
    weights = {}
    for predicate in ("hasGrossWeight", "hasTareWeight", "hasNetWeight"):
        node = DATA.value(iri("ex:weighing"), iri("dn:" + predicate))
        weights[predicate] = DATA.value(node, iri("schema:value")).toPython()
        assert DATA.value(node, QUDT.hasUnit) == UNIT.TONNE
    assert weights["hasGrossWeight"] - weights["hasTareWeight"] == weights["hasNetWeight"] == Decimal("28.08")
    delivered = DATA.value(iri("ex:item"), iri("dn:hasDeliveredQuantity"))
    assert delivered != DATA.value(iri("ex:weighing"), iri("dn:hasNetWeight"))
    assert DATA.value(delivered, iri("schema:value")).toPython() == weights["hasNetWeight"]


def test_approved_header_mapping_replaces_the_local_vso_dates():
    assert DATA.value(iri("ex:note"), iri("dn:issueDate")) == Literal("2026-06-10", datatype=XSD.date)
    assert DATA.value(iri("ex:note"), iri("dn:issueTime")) == Literal("15:51:00", datatype=XSD.time)
    assert DATA.value(iri("ex:note"), iri("adms:identifier")) == iri("ex:note-id")
    assert DATA.value(iri("ex:delivery"), iri("dn:hasSupplierParticipation")) == iri("ex:supplier")
    assert not list(DATA.objects(iri("ex:delivery"), iri("dn:hasDeliveryNumber")))
    assert not list(DATA.objects(iri("ex:note"), iri("part:hasParticipation")))
    for name in ("ex:delivery-date", "ex:delivery-date-value", "ex:delivery-time",
                 "ex:delivery-time-value", "ef:delivery-date", "ef:delivery-time"):
        assert not list(DATA.triples((iri(name), None, None)))
        assert not list(DATA.triples((None, None, iri(name))))
    for field in ("lieferauftrag.lieferdatum", "lieferauftrag.lieferzeit"):
        entry = next(row for row in MAPPING["fields"] if row["field"] == field)
        assert entry["status"] == "direkt"
        assert "8. Oktober 2026" in entry["note"]


def test_unknowns_and_time_meanings_are_not_invented():
    for predicate in ("doc:issued", "dn:weighingDate", "dn:weighingTime",
                      "dn:handoverDate", "dn:handoverTime", "dn:timeZoneOffset"):
        assert not list(DATA.triples((None, iri(predicate), None)))
    for role in ("ReceiverRole", "PickupPartyRole", "DriverRole", "SellerRole", "ShipperRole", "IssuerRole"):
        assert not list(DATA.subjects(iri("part:hasRole"), iri("role:" + role)))
    assert len(set(DATA.subjects(RDF.type, iri("dn:TransportMeans")))) == 1
    assert len(set(DATA.subjects(RDF.type, iri("person:Person")))) == 1
    assert str(DATA.value(iri("ex:weigher"), iri("person:givenName"))) == "U."
    assert not list(DATA.objects(iri("ex:recipient-number-reference"), iri("dn:hasReferenceTarget")))
    assert not list(DATA.objects(iri("ex:site-address"), iri("addr:houseNumber")))
    for predicate in ("dn:sourceLineNumber", "dn:deliveryDate", "dn:hasDeliveryId",
                      "dn:hasDeliveryNumber", "dn:transportMeansType", "dn:hasDriverParticipation"):
        assert not list(DATA.triples((None, iri(predicate), None)))
    assert not list(DATA.subjects(RDF.type, iri("org:LegalEntity")))
    assert not list(DATA.subjects(RDF.type, iri("dn:Consignment")))


def test_unloading_phone_has_no_invented_named_owner():
    assert DATA.value(iri("ex:site"), iri("contact:hasContactPoint")) == iri("ex:unloading-contact")
    assert DATA.value(iri("ex:unloading-contact"), iri("contact:hasContactMethod")) == iri("ex:unloading-phone")
    assert str(DATA.value(iri("ex:unloading-phone"), iri("contact:contactValue"))) == "0172 7269571"
    assert not list(DATA.triples((iri("ex:weigher"), iri("contact:hasContactPoint"), None)))


def test_delivery_type_is_direct_without_interpreting_zug_as_a_vehicle_type():
    assert DATA.value(iri("ex:delivery"), iri("dn:deliveryType")) == Literal(
        SOURCE["transport"]["lieferart"])
    assert list(DATA.subjects(iri("dn:deliveryType"), None)) == [iri("ex:delivery")]
    for name in ("ex:delivery-mode", "ex:delivery-mode-value", "ef:delivery-mode"):
        assert not list(DATA.triples((iri(name), None, None)))
        assert not list(DATA.triples((None, None, iri(name))))
