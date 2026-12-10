import re

import pytest
from owlrl import DeductiveClosure, OWLRL_Semantics
from pyshacl import validate
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, SKOS

from test_delivery_mvp import DN, DOC, MODULE, PART, PERSON, ROLE, check, contracts, example


EX = Namespace("https://example.org/role-links/")
AGENT = Namespace("https://w3id.org/constructx/agent#")
PART_ROLE = Namespace("https://w3id.org/constructx/vocab/participation-role#")
ROLES = {
    "Supplier": ("SupplierRole", "Delivery"),
    "Client": ("CommissioningPartyRole", "Delivery"),
    "Seller": ("SellerRole", "Delivery"),
    "Shipper": ("ShipperRole", "Delivery"),
    "Buyer": ("BuyerRole", "Delivery"),
    "Receiver": ("ReceiverRole", "Delivery"),
    "Issuer": ("IssuerRole", "Document"),
    "Manufacturer": ("ManufacturerRole", "Item"),
    "Carrier": ("CarrierRole", "Shipment"),
    "Driver": ("DriverRole", "TransportStage"),
    "PickupParty": ("PickupPartyRole", "Shipment"),
}


def role_graph(stem, context_class=None, context=EX.context):
    role, default_class = ROLES[stem]
    role_iri = PART_ROLE[role] if stem in {"Supplier", "Client"} else ROLE[role]
    kind = context_class or default_class
    data = Graph()
    data.add((context, RDF.type, DOC.Document if kind == "Document" else DN[kind]))
    if kind == "Delivery":
        data.add((context, DN.hasItem, EX.item))
        data.add((EX.item, RDF.type, DN.Item))
    elif kind in {"Item", "Shipment"}:
        data.add((EX.delivery, RDF.type, DN.Delivery))
        item = context if kind == "Item" else EX.item
        data.add((EX.delivery, DN.hasItem, item))
        data.add((item, RDF.type, DN.Item))
        if kind == "Shipment":
            data.add((EX.delivery, DN.hasShipment, context))
    data.add((context, DN[f"has{stem}Participation"], EX.participation))
    data.add((EX.participation, RDF.type, PART.Participation))
    data.add((EX.participation, PART.hasContext, context))
    data.add((EX.participation, PART.hasParticipant, EX.agent))
    data.add((EX.participation, PART.hasRole, role_iri))
    data.add((EX.agent, RDF.type, AGENT.Agent))
    if stem == "Driver":
        data.add((EX.agent, RDF.type, PERSON.Person))
        data.add((EX.agent, PERSON.fullName, Literal("Alex Driver")))
        data.add((EX.agent, PERSON.givenName, Literal("Alex")))
    data.add((role_iri, RDF.type, PART.Role))
    return data


@pytest.mark.parametrize("stem", ROLES)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_all_role_links_validate_without_needing_materialization(stem, inference):
    ontology, shapes, _ = contracts()
    conforms, _, report = validate(role_graph(stem), ont_graph=ontology, shacl_graph=shapes,
                                  inference=inference, do_owl_imports=False)
    assert conforms, report


@pytest.mark.parametrize("stem", ["Carrier", "PickupParty"])
@pytest.mark.parametrize("kind", ["Shipment", "Consignment", "TransportStage"])
def test_transport_roles_keep_each_supported_context(stem, kind):
    conforms, _, report = check(role_graph(stem, kind))
    assert conforms, report


@pytest.mark.parametrize("stem", ROLES)
@pytest.mark.parametrize("defect", [
    "wrong-role", "missing-role", "missing-context", "different-context",
    "direct-agent", "literal", "blank-participation", "missing-participant",
    "wrong-source-type", "untyped-participation",
])
def test_role_links_reject_inconsistent_graphs(stem, defect):
    data = role_graph(stem)
    predicate = DN[f"has{stem}Participation"]
    if defect == "wrong-role":
        data.set((EX.participation, PART.hasRole, EX.other_role))
        data.add((EX.other_role, RDF.type, PART.Role))
    elif defect == "missing-role":
        data.remove((EX.participation, PART.hasRole, None))
    elif defect == "missing-context":
        data.remove((EX.participation, PART.hasContext, None))
    elif defect == "different-context":
        data.add((EX.other_context, RDF.type, DN[ROLES[stem][1]]))
        if ROLES[stem][1] == "Delivery":
            data.add((EX.other_context, DN.hasItem, EX.other_item))
            data.add((EX.other_item, RDF.type, DN.Item))
        data.set((EX.participation, PART.hasContext, EX.other_context))
    elif defect in ("direct-agent", "literal"):
        data.set((EX.context, predicate, EX.agent if defect == "direct-agent" else Literal("buyer")))
    elif defect == "blank-participation":
        blank = BNode()
        for p, o in list(data.predicate_objects(EX.participation)):
            data.add((blank, p, o))
        data.remove((EX.participation, None, None))
        data.set((EX.context, predicate, blank))
    elif defect == "missing-participant":
        data.remove((EX.participation, PART.hasParticipant, None))
    elif defect == "wrong-source-type":
        data.remove((EX.context, RDF.type, None))
        data.add((EX.context, RDF.type, AGENT.Agent))
    elif defect == "untyped-participation":
        data.remove((EX.participation, RDF.type, None))
    conforms, _, report = check(data)
    assert not conforms, report
    if defect in ("missing-context", "different-context"):
        assert "DN-PART-CONTEXT" in report


@pytest.mark.parametrize("stem", ["Buyer", "Client"])
def test_role_link_does_not_require_generic_forward_triple_or_exclude_multiple_participants(stem):
    data = role_graph(stem)
    predicate = DN[f"has{stem}Participation"]
    role = PART_ROLE.CommissioningPartyRole if stem == "Client" else ROLE.BuyerRole
    assert not list(data.triples((None, PART.hasParticipation, None)))
    data.add((EX.context, predicate, EX.second))
    data.add((EX.second, RDF.type, PART.Participation))
    data.add((EX.second, PART.hasContext, EX.context))
    data.add((EX.second, PART.hasRole, role))
    data.add((EX.second, PART.hasParticipant, EX.other_agent))
    data.add((EX.other_agent, RDF.type, AGENT.Agent))
    conforms, _, report = check(data)
    assert conforms, report
    data.set((EX.second, PART.hasParticipant, EX.agent))
    conforms, _, report = check(data)
    assert not conforms and "PART-050" in report


@pytest.mark.parametrize("stem", ROLES)
def test_older_reverse_only_graphs_remain_valid(stem):
    data = role_graph(stem)
    data.remove((EX.context, DN[f"has{stem}Participation"], EX.participation))
    conforms, _, report = check(data)
    assert conforms, report


def test_inverse_and_specializations_do_not_equate_all_roles():
    ontology, _, reference = contracts()
    local_roles = {s for s in reference.subjects(RDF.type, PART.Role) if str(s).startswith(str(ROLE))}
    assert local_roles == {ROLE[role] for stem, (role, _) in ROLES.items()
                           if stem not in {"Supplier", "Client"}}
    assert (PART.hasParticipation, OWL.inverseOf, PART.hasContext) in ontology
    assert not list(ontology.objects(PART.hasParticipation, RDFS.domain))
    for stem in ROLES:
        prop = DN[f"has{stem}Participation"]
        assert (prop, RDF.type, OWL.ObjectProperty) in ontology
        assert (prop, RDFS.subPropertyOf, PART.hasParticipation) in ontology
        assert (prop, RDFS.range, PART.Participation) in ontology
        assert not list(ontology.objects(prop, OWL.inverseOf))
    data = role_graph("Buyer")
    data.remove((EX.participation, PART.hasContext, None))
    inferred = data + ontology
    DeductiveClosure(OWLRL_Semantics).expand(inferred)
    assert (EX.context, PART.hasParticipation, EX.participation) in inferred
    assert (EX.participation, PART.hasContext, EX.context) in inferred
    assert (EX.context, DN.hasSellerParticipation, EX.participation) not in inferred
    assert (EX.context, DN.hasClientParticipation, EX.participation) not in inferred


def test_client_link_reuses_existing_role_without_equating_client_and_buyer():
    ontology, _, _ = contracts()
    assert (DN.hasClientParticipation, RDFS.domain, DN.Delivery) in ontology
    assert not list(ontology.predicate_objects(ROLE.CommissioningPartyRole))
    data = role_graph("Client")
    inferred = data + ontology
    DeductiveClosure(OWLRL_Semantics).expand(inferred)
    assert (EX.context, PART.hasParticipation, EX.participation) in inferred
    assert (EX.context, DN.hasBuyerParticipation, EX.participation) not in inferred
    assert (EX.participation, PART.hasRole, ROLE.BuyerRole) not in inferred
    data.set((EX.participation, PART.hasRole, ROLE.BuyerRole))
    conforms, _, report = check(data)
    assert not conforms and "DEL-PART-CLIENT" in report


def test_same_agent_can_have_distinct_client_and_buyer_participations():
    data = role_graph("Client")
    data.add((EX.context, DN.hasBuyerParticipation, EX.buyer))
    data.add((EX.buyer, RDF.type, PART.Participation))
    data.add((EX.buyer, PART.hasContext, EX.context))
    data.add((EX.buyer, PART.hasRole, ROLE.BuyerRole))
    data.add((EX.buyer, PART.hasParticipant, EX.agent))
    conforms, _, report = check(data)
    assert conforms, report


@pytest.mark.parametrize("stem", ["Client", "Supplier"])
def test_general_core_role_remains_valid_outside_delivery(stem):
    data = role_graph(stem, context_class="Location")
    data.remove((EX.context, DN[f"has{stem}Participation"], EX.participation))
    data.add((EX.context, PART.hasParticipation, EX.participation))
    conforms, _, report = check(data)
    assert conforms, report


def test_general_core_link_accepts_blank_context_and_foreign_role():
    data = role_graph("Buyer", context=BNode())
    context = data.value(EX.participation, PART.hasContext)
    data.remove((context, DN.hasBuyerParticipation, None))
    data.add((context, PART.hasParticipation, EX.participation))
    data.set((EX.participation, PART.hasRole, EX.foreign_role))
    data.add((EX.foreign_role, RDF.type, PART.Role))
    conforms, _, report = check(data)
    assert conforms, report


def test_all_roles_example_and_documented_buyer_example_validate():
    data = example("all-role-participations.ttl")
    ontology, shapes, _ = contracts()
    conforms, _, report = validate(data, ont_graph=ontology, shacl_graph=shapes,
                                  inference="none", do_owl_imports=False)
    assert conforms, report
    for stem in ROLES:
        assert len(list(data.triples((None, DN[f"has{stem}Participation"], None)))) == 1
    text = (MODULE / "docs/10_delivery-roles.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```turtle\s*\n(.*?)```", text, re.DOTALL)
    assert blocks
    for block in blocks:
        conforms, _, report = check(Graph().parse(data=block, format="turtle"))
        assert conforms, report


def test_real_example_reuses_buyer_and_carrier_without_changing_supplier_role():
    data = example("LS Baresel.ttl")
    ex = Namespace("https://example.org/delivery-note/1630516/")
    assert (ex.delivery, DN.hasBuyerParticipation, ex.buyer) in data
    assert (ex.shipment, DN.hasCarrierParticipation, ex.carrier) in data
    assert (ex.delivery, DN.hasSupplierParticipation, ex.supplier) in data
    assert not list(data.objects(ex.delivery, DN.hasSellerParticipation))
    assert (ex.delivery, DN.hasItem, ex.item) in data
    assert (ex.note, RDF.type, DOC.Document) in data
