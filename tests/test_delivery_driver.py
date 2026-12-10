import json

import pytest
from bs4 import BeautifulSoup
from owlrl import DeductiveClosure, OWLRL_Semantics
from rdflib import BNode, Graph, Literal, Namespace, RDF, RDFS

from test_delivery_mvp import DN, MODULE, PART, PERSON, ROLE, check, contracts
from test_delivery_participation_links import EX, role_graph


ORG = Namespace("https://w3id.org/constructx/organization#")
SH = Namespace("http://www.w3.org/ns/shacl#")
DSH = Namespace("https://w3id.org/constructx/shapes/delivery/core#")


def driver_graph():
    data = role_graph("Driver")
    data.add((EX.context, DN.hasTransportMeans, EX.vehicle))
    data.add((EX.vehicle, RDF.type, DN.TransportMeans))
    data.add((EX.participation, DN.hasAssignedTransportMeans, EX.vehicle))
    return data


@pytest.mark.parametrize("variant", [
    "with-vehicle", "no-assignment", "no-known-vehicle", "multiple-vehicles",
    "blank-vehicle", "multiple-drivers", "same-person-pickup", "shared-vehicle-two-stages",
    "stage-subclass", "reverse-only",
])
def test_valid_driver_contexts_and_optional_vehicle_assignment(variant):
    data = driver_graph()
    if variant in {"no-assignment", "no-known-vehicle"}:
        data.remove((EX.participation, DN.hasAssignedTransportMeans, None))
        if variant == "no-known-vehicle":
            data.remove((EX.context, DN.hasTransportMeans, None))
    elif variant in {"multiple-vehicles", "blank-vehicle"}:
        vehicle = BNode() if variant == "blank-vehicle" else EX.vehicle2
        data.add((vehicle, RDF.type, DN.TransportMeans))
        data.add((EX.context, DN.hasTransportMeans, vehicle))
        data.add((EX.participation, DN.hasAssignedTransportMeans, vehicle))
    elif variant == "same-person-pickup":
        data.add((EX.pickup, RDF.type, PART.Participation))
        data.add((EX.pickup, PART.hasRole, ROLE.PickupPartyRole))
        data.add((EX.pickup, PART.hasContext, EX.context))
        data.add((EX.pickup, PART.hasParticipant, EX.agent))
        data.add((EX.context, DN.hasPickupPartyParticipation, EX.pickup))
    elif variant in {"multiple-drivers", "shared-vehicle-two-stages"}:
        stage = EX.context if variant == "multiple-drivers" else EX.stage2
        data.add((stage, RDF.type, DN.TransportStage))
        data.add((stage, DN.hasTransportMeans, EX.vehicle))
        data.add((stage, DN.hasDriverParticipation, EX.driver2))
        data.add((EX.driver2, RDF.type, PART.Participation))
        data.add((EX.driver2, PART.hasRole, ROLE.DriverRole))
        data.add((EX.driver2, PART.hasContext, stage))
        data.add((EX.driver2, PART.hasParticipant, EX.person2))
        data.add((EX.driver2, DN.hasAssignedTransportMeans, EX.vehicle))
        data.add((EX.person2, RDF.type, PERSON.Person))
        data.add((EX.person2, PERSON.fullName, Literal("Sam Driver")))
        data.add((EX.person2, PERSON.givenName, Literal("Sam")))
    elif variant == "stage-subclass":
        data.remove((EX.context, RDF.type, DN.TransportStage))
        data.add((EX.SpecialStage, RDFS.subClassOf, DN.TransportStage))
        data.add((EX.context, RDF.type, EX.SpecialStage))
    elif variant == "reverse-only":
        data.remove((EX.context, DN.hasDriverParticipation, EX.participation))
    conforms, _, report = check(data)
    assert conforms, report


@pytest.mark.parametrize("defect", [
    "generic-agent", "organization", "person-and-organization", "person-without-name",
    "pickup-role", "carrier-role", "vehicle-context", "consignment-context",
    "different-stage", "vehicle-not-in-stage", "vehicle-only-in-other-stage",
    "literal-vehicle", "untyped-vehicle", "assignment-on-person", "untyped-participation",
])
def test_invalid_driver_and_vehicle_assignments_are_rejected(defect):
    data = driver_graph()
    if defect in {"generic-agent", "organization"}:
        data.remove((EX.agent, RDF.type, PERSON.Person))
        data.remove((EX.agent, PERSON.fullName, None))
        data.remove((EX.agent, PERSON.givenName, None))
    if defect in {"organization", "person-and-organization"}:
        data.add((EX.agent, RDF.type, ORG.Organization))
        data.add((EX.agent, ORG.name, Literal("Carrier company")))
    elif defect == "person-without-name":
        data.remove((EX.agent, PERSON.fullName, None))
    elif defect in {"pickup-role", "carrier-role"}:
        data.remove((EX.context, DN.hasDriverParticipation, None))
        data.set((EX.participation, PART.hasRole,
                  ROLE.PickupPartyRole if defect == "pickup-role" else ROLE.CarrierRole))
    elif defect in {"vehicle-context", "consignment-context", "different-stage"}:
        cls = {"vehicle-context": DN.TransportMeans, "consignment-context": DN.Consignment,
               "different-stage": DN.TransportStage}[defect]
        data.add((EX.other_context, RDF.type, cls))
        data.set((EX.participation, PART.hasContext, EX.other_context))
        if defect == "different-stage":
            data.add((EX.other_context, DN.hasTransportMeans, EX.vehicle))
    elif defect in {"vehicle-not-in-stage", "vehicle-only-in-other-stage"}:
        data.remove((EX.context, DN.hasTransportMeans, EX.vehicle))
        if defect == "vehicle-only-in-other-stage":
            data.add((EX.stage2, RDF.type, DN.TransportStage))
            data.add((EX.stage2, DN.hasTransportMeans, EX.vehicle))
    elif defect == "literal-vehicle":
        data.set((EX.participation, DN.hasAssignedTransportMeans, Literal("truck")))
    elif defect == "untyped-vehicle":
        data.remove((EX.vehicle, RDF.type, DN.TransportMeans))
    elif defect == "assignment-on-person":
        data.remove((EX.participation, DN.hasAssignedTransportMeans, None))
        data.add((EX.agent, DN.hasAssignedTransportMeans, EX.vehicle))
    elif defect == "untyped-participation":
        data.remove((EX.participation, RDF.type, PART.Participation))
    conforms, _, report = check(data)
    assert not conforms, report
    assert "DEL-DRIVER" in report or defect in {"person-without-name", "different-stage"}, report


@pytest.mark.parametrize("defect", ["organization", "wrong-context"])
def test_reverse_only_driver_roles_cannot_bypass_domain_constraints(defect):
    data = role_graph("Driver")
    data.remove((EX.context, DN.hasDriverParticipation, None))
    if defect == "organization":
        data.remove((EX.agent, RDF.type, PERSON.Person))
        data.remove((EX.agent, PERSON.fullName, None))
        data.remove((EX.agent, PERSON.givenName, None))
        data.add((EX.agent, RDF.type, ORG.Organization))
        data.add((EX.agent, ORG.name, Literal("Carrier company")))
    else:
        data.remove((EX.context, RDF.type, DN.TransportStage))
        data.add((EX.context, RDF.type, DN.TransportMeans))
    conforms, _, report = check(data)
    assert not conforms and "DEL-DRIVER" in report


def test_pickup_and_driver_are_not_inferred_from_each_other():
    ontology, _, reference = contracts()
    for stem, other in (("Driver", "PickupParty"), ("PickupParty", "Driver")):
        data = role_graph(stem, context_class="TransportStage") + ontology + reference
        DeductiveClosure(OWLRL_Semantics).expand(data)
        assert (EX.context, PART.hasParticipation, EX.participation) in data
        assert (EX.context, DN[f"has{other}Participation"], EX.participation) not in data
        assert (EX.participation, PART.hasRole, ROLE[f"{other}Role"]) not in data


def test_new_relations_have_explicit_domains_and_targets():
    ontology, shapes, _ = contracts()
    for name, domain, target in (
        ("hasDriverParticipation", DN.TransportStage, PART.Participation),
        ("hasAssignedTransportMeans", PART.Participation, DN.TransportMeans),
    ):
        assert (DN[name], RDFS.domain, domain) in ontology
        assert (DN[name], RDFS.range, target) in ontology
        assert (DSH[name], SH.targetSubjectsOf, DN[name]) in shapes
        assert (DSH[name], SH["class"], domain) in shapes
    assert (DN.hasDriverParticipation, RDFS.subPropertyOf, PART.hasParticipation) in ontology
    assert not list(ontology.objects(DN.hasAssignedTransportMeans, RDFS.subPropertyOf))


def test_transport_stage_label_and_html_are_consistent():
    ontology, shapes, _ = contracts()
    expected = {Literal("Transport stage", lang="en"), Literal("Transportstufe", lang="de")}
    assert set(ontology.objects(DN.TransportStage, RDFS.label)) == expected
    assert set(shapes.objects(DSH.TransportStage, SH.name)) == expected
    soup = BeautifulSoup((MODULE / "docs/delivery.html").read_text(encoding="utf-8"), "html.parser")
    article = soup.find("article", id="TransportStage")
    assert article.find("h3").get_text(strip=True) == "Transport stage"
    assert "ShipmentStage" not in article.get_text()
    assert soup.select_one('.toc a[href="#TransportStage"]').get_text(strip=True) == "Transport stage"


def test_real_examples_do_not_invent_driver_identities():
    for name in ("LS Baresel.ttl", "LS MWS.ttl"):
        data = Graph().parse(MODULE / "examples" / name)
        assert not list(data.triples((None, DN.hasDriverParticipation, None)))
        assert not list(data.triples((None, PART.hasRole, ROLE.DriverRole)))


def test_generated_graph_includes_driver_links_and_transport_stage_label():
    soup = BeautifulSoup((MODULE / "docs/delivery.html").read_text(encoding="utf-8"), "html.parser")
    marker = "window.ontolensVisualization = "
    script = next(tag.get_text() for tag in soup.find_all("script") if marker in tag.get_text())
    visualization, _ = json.JSONDecoder().raw_decode(script.split(marker, 1)[1].lstrip())
    nodes = {node["data"]["id"]: node["data"] for node in visualization["elements"]["nodes"]}
    assert nodes[str(DN.TransportStage)]["label"] == "Transport stage"
    edges = [edge["data"] for edge in visualization["elements"]["edges"]]
    for name, source, target, label in (
        ("hasDriverParticipation", DN.TransportStage, PART.Participation, "has driver participation"),
        ("hasAssignedTransportMeans", PART.Participation, DN.TransportMeans, "has assigned transport means"),
    ):
        matches = [edge for edge in edges if edge.get("href") == f"#{name}"]
        assert len(matches) == 1, matches
        assert matches[0]["source"] == str(source)
        assert matches[0]["target"] == str(target)
        assert matches[0]["label"] == label
