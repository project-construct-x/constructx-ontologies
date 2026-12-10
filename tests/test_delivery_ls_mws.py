"""Lossless source coverage and explicit assumptions for the LS MWS example."""

import json
from decimal import Decimal

import pytest
from pyshacl import validate
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, SKOS, XSD
from rdflib.namespace import DCTERMS

from test_delivery_mvp import (
    ADMS, CONTACT, DN, MODULE, PART, PERSON, QUDT, ROLE, SCHEMA, UNIT, VSO, contracts,
)


EX = Namespace("https://example.org/delivery-note/L61AA0045582/")
EF = Namespace(str(EX) + "feature/")
ADDR = Namespace("https://w3id.org/constructx/address#")
ORG = Namespace("https://w3id.org/constructx/organization#")
SOURCE = json.loads((MODULE / "examples/LS MWS.json").read_text(encoding="utf-8-sig"),
                    parse_float=Decimal)
DATA = Graph().parse(MODULE / "examples/LS MWS.ttl")

# Source path -> named target, predicate, transformation; no JSON or TTL is rewritten.
TARGETS = {
    "lieferauftrag.ausfuehrung": ("document-edition-value", SCHEMA.value, "text"),
    "lieferauftrag.lieferscheinnummer": ("note-id", SKOS.notation, "text"),
    "lieferauftrag.warenausgang": ("goods-issue-date-value", SCHEMA.value, "date"),
    "lieferauftrag.versandart": ("delivery", DN.deliveryType, "text"),
    "lieferant.name": ("makadamwerk", ORG.name, "text"),
    "lieferant.werk": ("plant", DN.locationName, "text"),
    "lieferant.werkskennzeichen": ("plant-id", SKOS.notation, "text"),
    "lieferant.adresse.strasse": ("supplier-address", ADDR.streetName, "street"),
    "lieferant.adresse.plz": ("supplier-address", ADDR.postalCode, "text"),
    "lieferant.adresse.ort": ("supplier-address", ADDR.localityName, "text"),
    "lieferant.kontakt.telefon": ("supplier-phone", CONTACT.contactValue, "text"),
    "lieferant.kontakt.fax": ("supplier-fax", CONTACT.contactValue, "text"),
    "lieferant.kontakt.email": ("supplier-email", CONTACT.contactValue, "text"),
    "kunde.kundennummer": ("customer-id", SKOS.notation, "text"),
    "kunde.name": ("eurovia", ORG.name, "text"),
    "kunde.organisationseinheit": ("customer-unit", ORG.name, "text"),
    "kunde.adresse.strasse": ("buyer-address", ADDR.streetName, "street"),
    "kunde.adresse.plz": ("buyer-address", ADDR.postalCode, "text"),
    "kunde.adresse.ort": ("buyer-address", ADDR.localityName, "text"),
    "lieferort.spediteurnummer": ("carrier-number-id", SKOS.notation, "text"),
    "lieferort.empfangsortnummer": ("site-id", SKOS.notation, "text"),
    "lieferort.baustelle": ("site", DN.locationName, "text"),
    "lieferort.adresse.plz": ("site-address", ADDR.postalCode, "text"),
    "lieferort.adresse.ort": ("site-address", ADDR.localityName, "text"),
    "material.artikelnummer": ("item-id", SKOS.notation, "text"),
    "material.bezeichnung": ("item", DN.itemName, "text"),
    "material.zusatzangabe": ("material-additional-info-value", SCHEMA.value, "text"),
    "material.ep_nummer": ("ep-id", SKOS.notation, "text"),
    "material.gueltig_bis": ("material-valid-until-value", SCHEMA.value, "date"),
    "material.norm": ("material-standard-value", SCHEMA.value, "text"),
    "material.herstellerwerk_ce": ("manufacturer-plant-ce-value", SCHEMA.value, "text"),
    "transport.fahrzeugkennzeichen": ("vehicle-id", SKOS.notation, "text"),
    "verwiegung.brutto.gewicht": ("gross-weight", SCHEMA.value, "decimal"),
    "verwiegung.brutto.einheit": ("gross-weight", QUDT.hasUnit, "unit"),
    "verwiegung.brutto.datum": ("gross-weighing", DN.weighingDate, "date"),
    "verwiegung.brutto.uhrzeit": ("gross-weighing", DN.weighingTime, "time"),
    "verwiegung.brutto.waage": ("gross-weighing", DN.scaleNumber, "text"),
    "verwiegung.brutto.belegnummer": ("gross-receipt-id", SKOS.notation, "text"),
    "verwiegung.tara.gewicht": ("tare-weight", SCHEMA.value, "decimal"),
    "verwiegung.tara.einheit": ("tare-weight", QUDT.hasUnit, "unit"),
    "verwiegung.tara.datum": ("tare-weighing", DN.weighingDate, "date"),
    "verwiegung.tara.uhrzeit": ("tare-weighing", DN.weighingTime, "time"),
    "verwiegung.tara.waage": ("tare-weighing", DN.scaleNumber, "text"),
    "verwiegung.tara.belegnummer": ("tare-receipt-id", SKOS.notation, "text"),
    "verwiegung.netto.gewicht": ("net-weight", SCHEMA.value, "decimal"),
    "verwiegung.netto.einheit": ("net-weight", QUDT.hasUnit, "unit"),
    "mengenfluss.liefermenge": ("delivered-quantity", SCHEMA.value, "decimal"),
    "mengenfluss.einheit": ("delivered-quantity", QUDT.hasUnit, "unit"),
    "bestaetigung.waeger": ("weigher-code-value", SCHEMA.value, "text"),
    "bestaetigung.fahrerunterschrift": ("driver-signature-value", SCHEMA.value, "boolean"),
    "bestaetigung.empfaengerunterschrift": ("recipient-signature-value", SCHEMA.value, "boolean"),
}


def leaves(value, path=""):
    if isinstance(value, dict):
        for key, item in value.items():
            yield from leaves(item, f"{path}.{key}".lstrip("."))
    else:
        yield path, value


def test_all_source_fields_are_covered():
    assert len(TARGETS) == 51
    assert set(TARGETS) == dict(leaves(SOURCE)).keys()
    # The user removed the old source node; field coverage still checks the JSON.
    assert DATA.value(EX.note, DN.issueDate) == Literal("2026-08-11", datatype=XSD.date)


@pytest.mark.parametrize("field", TARGETS)
def test_source_value_is_preserved_at_its_target(field):
    value = dict(leaves(SOURCE))[field]
    name, predicate, transform = TARGETS[field]
    values = list(DATA.objects(EX[name], predicate))
    if transform == "unit":
        assert value == "t"
        assert values == [UNIT.TONNE]
    elif transform == "street":
        assert len(values) == 1
        assert f"{values[0]} {DATA.value(EX[name], ADDR.houseNumber)}" == value
    else:
        datatype = {"date": XSD.date, "time": XSD.time, "decimal": XSD.decimal,
                    "boolean": XSD.boolean}.get(transform)
        assert values == [Literal(value, datatype=datatype)]


@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_example_conforms_without_loading_extra_reference_data(inference):
    ontology, shapes, _ = contracts()
    conforms, _, report = validate(DATA, ont_graph=ontology, shacl_graph=shapes,
                                  inference=inference, do_owl_imports=False)
    assert conforms, report


def test_weighing_metadata_is_not_merged_or_assigned_to_net():
    assert set(DATA.objects(EX.item, DN.hasWeighing)) == {
        EX["gross-weighing"], EX["tare-weighing"], EX["net-weighing"]}
    for stem, prop, number in (("gross", DN.hasGrossWeight, "1061"),
                               ("tare", DN.hasTareWeight, "1056")):
        weighing = EX[stem + "-weighing"]
        assert DATA.value(weighing, prop) == EX[stem + "-weight"]
        reference = DATA.value(weighing, DN.hasReference)
        identifier = DATA.value(reference, ADMS.identifier)
        assert DATA.value(identifier, SKOS.notation) == Literal(number)
        assert DATA.value(reference, DN.referenceKind) == Literal("Wiegebelegnummer")
    assert DATA.value(EX["net-weighing"], DN.hasNetWeight) == EX["net-weight"]
    for prop in (DN.weighingDate, DN.weighingTime, DN.scaleNumber, DN.hasReference):
        assert not list(DATA.objects(EX["net-weighing"], prop))
    gross, tare, net = [DATA.value(EX[name + "-weight"], SCHEMA.value).toPython()
                        for name in ("gross", "tare", "net")]
    assert gross - tare == net == Decimal("27.460")
    assert DATA.value(EX.item, DN.hasDeliveredQuantity) == EX["delivered-quantity"]
    assert EX["delivered-quantity"] != EX["net-weight"]
    assert set(DATA.subjects(RDF.type, SCHEMA.QuantitativeValue)) == {
        EX["gross-weight"], EX["tare-weight"], EX["net-weight"], EX["delivered-quantity"]}
    assert not list(DATA.triples((None, SCHEMA.unitCode, None)))
    assert not list(DATA.triples((None, SCHEMA.unitText, None)))


def test_roles_contacts_and_numbers_stay_in_the_evidenced_contexts():
    assert DATA.value(EX.note, ADMS.identifier) == EX["note-id"]
    for stem, actor, role in (("supplier", EX.makadamwerk, Namespace(
            "https://w3id.org/constructx/vocab/participation-role#").SupplierRole),
                              ("buyer", EX.eurovia, ROLE.BuyerRole)):
        assert DATA.value(EX.delivery, DN["has" + stem.title() + "Participation"]) == EX[stem]
        assert DATA.value(EX[stem], PART.hasParticipant) == actor
        assert DATA.value(EX[stem], PART.hasRole) == role
        assert DATA.value(EX[stem], PART.hasContext) == EX.delivery
        assignment = DATA.value(EX[stem], ADDR.hasLocationAssignment)
        assert DATA.value(assignment, ADDR.hasAssignedAddress) == EX[stem + "-address"]
    assert DATA.value(EX.supplier, CONTACT.hasContactPoint) == EX["supplier-contact"]
    assert len(list(DATA.objects(EX["supplier-contact"], CONTACT.hasContactMethod))) == 3
    assert DATA.value(EX.buyer, DN.hasAccountingReference) == EX["customer-reference"]
    assert DATA.value(EX["customer-reference"], ADMS.identifier) == EX["customer-id"]
    assert DATA.value(EX["customer-reference"], DN.hasReferenceTarget) == EX.eurovia
    assert DATA.value(EX.site, DN.hasReference) == EX["carrier-number-reference"]
    assert DATA.value(EX["carrier-number-reference"], ADMS.identifier) == EX["carrier-number-id"]
    assert not list(DATA.objects(EX["carrier-number-reference"], DN.hasReferenceTarget))
    assert DATA.value(EX.site, ADMS.identifier) == EX["site-id"]
    assert DATA.value(EX["customer-unit"], ORG.unitOf) == EX.eurovia
    assert not list(DATA.triples((None, DN.hasCarrierParticipation, None)))
    assert not list(DATA.triples((None, DN.hasReferenceIssuer, None)))


def test_local_features_are_defined_and_have_the_correct_owner():
    owners = {
        "document-edition": "note", "goods-issue-date": "shipment",
        "material-additional-info": "item",
        "material-valid-until": "item", "material-standard": "item",
        "manufacturer-plant-ce": "item", "weigher-code": "note",
        "driver-signature": "note", "recipient-signature": "note",
    }
    assert set(DATA.subjects(RDF.type, VSO.AssignedProperty)) == {EX[name] for name in owners}
    for name, owner in owners.items():
        assert list(DATA.subjects(VSO.hasProperty, EX[name])) == [EX[owner]]
        assert DATA.value(EX[name], VSO.hasPropertyReference) == EF[name]
        assert DATA.value(EX[name], VSO.hasPropertyState) == EX[name + "-value"]
        assert (EF[name], RDF.type, SKOS.Concept) in DATA
        assert DATA.value(EF[name], SKOS.inScheme) == EF.scheme
        assert DATA.value(EF[name], SKOS.definition)
    for name in ("driver-signature", "recipient-signature"):
        assert DATA.value(EX[name + "-value"], SCHEMA.value) == Literal(False)


def test_unresolved_source_meanings_are_not_invented():
    for predicate in (DN.deliveryDate, DN.issueTime, DN.handoverDate, DN.handoverTime,
                      DN.timeZoneOffset, DN.determinationMethod, DN.standardIdentification,
                      DN.termsCode, DN.hasManufacturerParticipation, DN.hasReceiverParticipation,
                      DN.hasSellerParticipation, DN.hasShipperParticipation,
                      DN.sourceLineNumber, DN.hasDeliveryId, DN.hasDeliveryNumber,
                      DN.hasDriverParticipation, OWL.sameAs):
        assert not list(DATA.triples((None, predicate, None)))
    assert not list(DATA.subjects(RDF.type, PERSON.Person))
    assert not list(DATA.objects(EX["site-address"], ADDR.streetName))
    assert DATA.value(EX.item, DN.hasReference) == EX["ep-reference"]
    assert DATA.value(EX["ep-reference"], DN.referenceKind) == Literal("EP-Nummer")
    assert not list(DATA.objects(EX["ep-reference"], DN.hasReferenceTarget))


def test_all_instances_are_named_typed_and_reachable():
    assert not any(isinstance(term, BNode) for triple in DATA for term in triple)
    subjects = set(DATA.subjects())
    assert all(list(DATA.objects(subject, RDF.type)) for subject in subjects)
    reachable = {EX.delivery}
    while True:
        found = reachable | {obj for subject, predicate, obj in DATA
                             if subject in reachable and predicate != RDF.type and obj in subjects}
        if found == reachable:
            break
        reachable = found
    assert reachable == subjects
    ontology, _, reference = contracts()
    for subject in subjects:
        if str(subject).startswith(("https://www.construct-x.org/vocab/",
                                    "https://w3id.org/constructx/vocab/")):
            assert set(DATA.triples((subject, None, None))) <= set((ontology + reference).triples(
                (subject, None, None)))
    assert (UNIT.TONNE, RDF.type, QUDT.Unit) in DATA


def test_transport_type_uses_explicit_source_text_without_inventing_a_trailer():
    assert DATA.value(EX.delivery, DN.deliveryType) == Literal(SOURCE["lieferauftrag"]["versandart"])
    assert list(DATA.subjects(DN.deliveryType, None)) == [EX.delivery]
    assert list(DATA.objects(EX.stage, DN.hasTransportMeans)) == [EX.vehicle]
    assert set(DATA.subjects(RDF.type, DN.TransportMeans)) == {EX.vehicle}
    assert list(DATA.subjects(DN.transportMeansType, None)) == [EX.vehicle]
    assert DATA.value(EX.vehicle, DN.transportMeansType) == Literal("LKW Sattel")
    assert str(DATA.value(EX.vehicle, DN.transportMeansType)) == (
        SOURCE["lieferauftrag"]["versandart"].split(" / ")[1])
    assert DATA.value(EX["vehicle-id"], SKOS.notation) == Literal(SOURCE["transport"]["fahrzeugkennzeichen"])
    for node in (EX["dispatch-method"], EX["dispatch-method-value"], EF["dispatch-method"]):
        assert not list(DATA.triples((node, None, None)))
        assert not list(DATA.triples((None, None, node)))
