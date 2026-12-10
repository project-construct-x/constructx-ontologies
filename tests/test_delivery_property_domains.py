import pytest
from bs4 import BeautifulSoup
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, URIRef

from test_delivery_mvp import DN, EX, MODULE, PART, check, contracts, mvp_fixture


ADDR = Namespace("https://w3id.org/constructx/address#")
SH = Namespace("http://www.w3.org/ns/shacl#")
DSH = Namespace("https://w3id.org/constructx/shapes/delivery/core#")
DOMAINS = {
    "hasAccountingReference": (PART.Participation, DN.Location),
    "hasContactPerson": (PART.Participation, DN.Location),
    "hasDeliveryLocation": (DN.Delivery, DN.Shipment, DN.Consignment),
    "hasDeliveryTerms": (DN.Shipment, DN.Consignment),
    "hasHandoverEvent": (DN.Shipment,),
    "hasLocation": (PART.Participation, DN.Shipment),
    "hasOrderReference": (DN.Delivery, DN.Item),
    "hasTransportStage": (DN.Shipment, DN.Consignment),
    "hasWeighing": (DN.Item, DN.Shipment, DN.Consignment),
    "timeZoneOffset": (ADDR.Address,),
}
OWNERS = {
    PART.Participation: EX.shipper,
    DN.Location: EX.location,
    DN.Delivery: EX.delivery,
    DN.Shipment: EX.shipment,
    DN.Consignment: EX.consignment1,
    DN.Item: EX.item1,
    ADDR.Address: EX.address,
}
WRONG_OWNERS = {
    "hasAccountingReference": EX.company,
    "hasContactPerson": EX.person,
    "hasDeliveryLocation": EX.item1,
    "hasDeliveryTerms": EX.delivery,
    "hasHandoverEvent": EX.consignment1,
    "hasLocation": EX.delivery,
    "hasOrderReference": EX.shipment,
    "hasTransportStage": EX.item1,
    "hasWeighing": EX.delivery,
    "timeZoneOffset": EX.weighing,
}
VALUES = {
    "hasAccountingReference": EX["cost-centre"],
    "hasContactPerson": EX.person,
    "hasDeliveryLocation": EX.site,
    "hasDeliveryTerms": EX.terms,
    "hasHandoverEvent": EX.handover,
    "hasLocation": EX.site,
    "hasOrderReference": EX.order1,
    "hasTransportStage": EX.stage1,
    "hasWeighing": EX.weighing,
    "timeZoneOffset": Literal("+01:00"),
}


def context_fixture():
    data = mvp_fixture()
    data.add((EX.location, RDF.type, DN.Location))
    data.add((EX.terms, RDF.type, DN.DeliveryTerms))
    data.add((EX.handover, RDF.type, DN.HandoverEvent))
    return data


@pytest.mark.parametrize("name,classes", DOMAINS.items())
def test_domain_and_subject_shape_express_the_same_alternatives(name, classes):
    ontology, shapes, _ = contracts()
    domains = list(ontology.objects(DN[name], RDFS.domain))
    assert len(domains) == 1, "Separate domains would mean intersection, not union"
    assert (DSH[name], SH.targetSubjectsOf, DN[name]) in shapes
    if len(classes) == 1:
        assert domains == list(classes)
        assert set(shapes.objects(DSH[name], SH["class"])) == set(classes)
        assert not list(shapes.objects(DSH[name], SH["or"]))
    else:
        assert (domains[0], RDF.type, OWL.Class) in ontology
        assert set(ontology.items(ontology.value(domains[0], OWL.unionOf))) == set(classes)
        alternatives = shapes.items(shapes.value(DSH[name], SH["or"]))
        assert {shapes.value(node, SH["class"]) for node in alternatives} == set(classes)
        assert not list(shapes.objects(DSH[name], SH["class"]))


@pytest.mark.parametrize("name,owner_class", [
    (name, owner_class) for name, classes in DOMAINS.items() for owner_class in classes
])
def test_each_domain_alternative_validates_without_inference(name, owner_class):
    data = context_fixture()
    data.add((OWNERS[owner_class], DN[name], VALUES[name]))
    conforms, _, report = check(data)
    assert conforms, report


@pytest.mark.parametrize("name", DOMAINS)
@pytest.mark.parametrize("untyped", [False, True], ids=["wrong-type", "untyped"])
def test_wrong_or_missing_subject_type_is_rejected(name, untyped):
    data = context_fixture()
    subject = EX.untyped if untyped else WRONG_OWNERS[name]
    data.add((subject, DN[name], VALUES[name]))
    conforms, results, report = check(data)
    assert not conforms, report
    assert any(
        results.value(result, SH.focusNode) == subject
        and results.value(result, SH.sourceShape) == DSH[name]
        for result in results.subjects(RDF.type, SH.ValidationResult)
    ), report


@pytest.mark.parametrize("name", DOMAINS)
def test_value_constraints_are_preserved(name):
    data = context_fixture()
    subject = OWNERS[DOMAINS[name][0]]
    data.add((subject, DN[name], Literal(7)))
    conforms, results, report = check(data)
    assert not conforms, report
    assert any(
        results.value(result, SH.focusNode) == subject
        and results.value(result, SH.resultPath) == DN[name]
        for result in results.subjects(RDF.type, SH.ValidationResult)
    ), report


@pytest.mark.parametrize("name", ["hasAccountingReference", "hasContactPerson"])
def test_delivery_location_is_accepted_as_location_subclass(name):
    data = context_fixture()
    assert (EX.site, RDF.type, DN.Location) not in data
    data.add((EX.site, DN[name], VALUES[name]))
    conforms, _, report = check(data)
    assert conforms, report


def test_exactly_four_domain_or_range_omissions_remain_intentional():
    ontology = Graph().parse(MODULE / "ontology/conx-del.ttl")
    properties = {
        term for kind in (OWL.ObjectProperty, OWL.DatatypeProperty)
        for term in ontology.subjects(RDF.type, kind)
        if isinstance(term, URIRef) and str(term).startswith(str(DN))
    }
    assert {p for p in properties if not list(ontology.objects(p, RDFS.domain))} == {
        DN.hasReference, DN.description, DN.note,
    }
    assert {p for p in properties if not list(ontology.objects(p, RDFS.range))} == {
        DN.hasReferenceTarget,
    }
    for prop in (DN.hasReference, DN.hasReferenceTarget, DN.description, DN.note):
        comments = list(ontology.objects(prop, RDFS.comment))
        assert any(c.language == "de" and "bewusst offen" in str(c) for c in comments)
        assert any(c.language == "en" and "intentionally open" in str(c) for c in comments)
    for name in ("hasReference", "description", "note"):
        _, shapes, _ = contracts()
        assert not list(shapes.objects(DSH[name], SH["class"]))
        assert not list(shapes.objects(DSH[name], SH["or"]))
    for shape in shapes.objects(DSH.hasReferenceTarget, SH.property):
        assert not list(shapes.objects(shape, SH["class"]))
        assert shapes.value(shape, SH.nodeKind) == SH.BlankNodeOrIRI


@pytest.mark.parametrize("name,value", [
    ("hasReference", EX["unknown-reference"]),
    ("description", Literal("Zusatzbeschreibung", lang="de")),
    ("note", Literal("Originalangabe")),
])
@pytest.mark.parametrize("typed", [False, True])
def test_open_domain_accepts_arbitrary_subject_without_retyping(name, value, typed):
    data = context_fixture()
    if typed:
        data.add((EX.arbitrary, RDF.type, EX.ExternalClass))
    data.add((EX.arbitrary, DN[name], value))
    before = set(data)
    conforms, _, report = check(data)
    assert conforms, report
    assert set(data) == before


@pytest.mark.parametrize("target", [EX.unknownTarget, BNode("unknown-target")])
def test_reference_target_does_not_require_a_known_class(target):
    data = context_fixture()
    data.add((EX["unknown-reference"], DN.hasReferenceTarget, target))
    conforms, _, report = check(data)
    assert conforms, report


@pytest.mark.parametrize("name,value", [
    ("hasReference", Literal("not a reference node")),
    ("hasReference", EX.untypedReference),
    ("description", Literal(7)),
    ("description", Literal(" ")),
    ("note", EX.notText),
    ("note", Literal(" ")),
])
def test_open_domain_still_validates_its_values(name, value):
    data = context_fixture()
    data.add((EX.arbitrary, DN[name], value))
    conforms, _, report = check(data)
    assert not conforms, report


def test_open_reference_range_still_rejects_literals():
    data = context_fixture()
    data.add((EX["unknown-reference"], DN.hasReferenceTarget, Literal("not a resource")))
    conforms, _, report = check(data)
    assert not conforms, report


def test_domain_contract_and_exceptions_are_documented():
    catalogue = (MODULE / "docs/05_term-catalog.md").read_text(encoding="utf-8")
    shape_reference = (MODULE / "docs/07_core-shapes.md").read_text(encoding="utf-8")
    for name in DOMAINS:
        line = next(line for line in catalogue.splitlines() if f"`conx-del:{name}`" in line)
        assert "open" not in line
        assert f"| {name} |" in shape_reference
    decisions = (MODULE / "docs/11_domain-decisions.md").read_text(encoding="utf-8")
    for name in ("hasReference", "hasReferenceTarget", "description", "note"):
        assert f"| `{name}` |" in decisions
    assert "owl:unionOf" in decisions
    assert "EstimatedDespatchPeriod" in decisions
    assert "PostalAddress/TimezoneOffset" in decisions


def test_ontolens_html_retains_only_the_four_intentional_domain_range_warnings():
    html = (MODULE / "docs/delivery.html").read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    report = soup.select_one("#quality-report")
    assert report is not None
    warnings = {
        link.get_text(" ", strip=True) for link in report.select("a")
        if " has no domain" in link.get_text() or " has no range" in link.get_text()
    }
    assert warnings == {
        "conx-del:hasReference has no domain",
        "conx-del:hasReferenceTarget has no range",
        "conx-del:description has no domain",
        "conx-del:note has no domain",
    }
    for name in DOMAINS:
        term = soup.find(id=name)
        assert term is not None
        assert "Domain" in term.get_text(" ", strip=True)
    for name in ("hasReference", "hasReferenceTarget", "description", "note"):
        assert "intentionally open" in soup.find(id=name).get_text(" ", strip=True)
    source = Graph().parse(MODULE / "ontology/conx-del.ttl")
    download = Graph().parse(MODULE / "docs/downloads/conx-del.ttl")
    from rdflib.compare import isomorphic

    assert isomorphic(source, download)
