import re
from pathlib import Path

import markdown
import pytest
from bs4 import BeautifulSoup
from rdflib import Graph, Literal, Namespace, OWL, RDF, RDFS


MODULE = Path(__file__).resolve().parents[1] / "modules/domain/delivery"
DEL = Namespace("https://w3id.org/constructx/delivery#")
SH = Namespace("http://www.w3.org/ns/shacl#")
PROPERTY_NAMES = (
    "hasDeliveredQuantity", "hasGrossWeight", "hasAccountingReference", "hasAssignedTransportMeans",
    "hasBuyerParticipation", "hasCarrierParticipation", "hasClientParticipation", "hasConsignment",
    "hasContactPerson", "hasDeliveryId", "hasDeliveryLocation", "hasDeliveryNumber",
    "hasDeliveryTerms", "hasDriverParticipation", "hasHandoverEvent", "hasIssuerParticipation", "hasItem",
    "hasLocation", "hasManufacturerParticipation", "hasOrderLineReference",
    "hasOrderReference", "hasPickupPartyParticipation", "hasReceiverParticipation",
    "hasReference", "hasRelatedItem", "hasSellerParticipation", "hasShipment",
    "hasShipperParticipation", "hasSupplierParticipation", "hasTransportMeans",
    "hasTransportStage", "hasWeighing", "hasNetWeight", "hasPackQuantity",
    "hasReferenceIssuer", "hasReferenceTarget", "referencesOrder", "hasTareWeight",
    "transportsItem",
)


@pytest.fixture(scope="module")
def ontology():
    return Graph().parse(MODULE / "ontology/conx-del.ttl")


@pytest.fixture(scope="module")
def shapes():
    return Graph().parse(MODULE / "shapes/conx-del-core.shacl.ttl")


@pytest.fixture(scope="module")
def html():
    return BeautifulSoup((MODULE / "docs/delivery.html").read_text(encoding="utf-8"),
                         "html.parser")


def english_label(name):
    words = re.findall(r"[A-Z]?[a-z]+", name)
    return " ".join("ID" if word == "Id" else word.lower() for word in words)


def test_object_property_iris_match_the_current_contract(ontology):
    assert set(ontology.subjects(RDF.type, OWL.ObjectProperty)) == {
        DEL[name] for name in PROPERTY_NAMES
    }


@pytest.mark.parametrize("name", PROPERTY_NAMES)
def test_object_labels_are_bilingual_relations_matching_the_iri(ontology, name):
    labels = list(ontology.objects(DEL[name], RDFS.label))
    assert len(labels) == 2
    assert {label.language for label in labels} == {"de", "en"}
    assert Literal(english_label(name), lang="en") in labels
    german = next(str(label) for label in labels if label.language == "de")
    prefix = {"referencesOrder": "referenziert ", "transportsItem": "transportiert "}
    assert german.startswith(prefix.get(name, "hat "))
    assert all(str(label) == " ".join(str(label).split()) for label in labels)
    assert all("\ufffd" not in str(label) for label in labels)


@pytest.mark.parametrize("name", PROPERTY_NAMES)
def test_property_shapes_use_the_same_bilingual_labels(ontology, shapes, name):
    targets = list(shapes.subjects(SH.targetSubjectsOf, DEL[name]))
    assert len(targets) == 1
    assert set(shapes.objects(targets[0], SH.name)) == set(ontology.objects(DEL[name], RDFS.label))


@pytest.mark.parametrize("name", PROPERTY_NAMES)
def test_comments_cover_the_declared_context_and_target(ontology, name):
    comments = list(ontology.objects(DEL[name], RDFS.comment))
    assert {comment.language for comment in comments} == {"de", "en"}
    assert all(str(comment).strip() and "\ufffd" not in str(comment) for comment in comments)
    english = " ".join(str(c) for c in comments if c.language == "en")
    normalized = re.sub(r"[^a-z]", "", english.lower())
    for predicate in (RDFS.domain, RDFS.range):
        for expression in ontology.objects(DEL[name], predicate):
            union = ontology.value(expression, OWL.unionOf)
            classes = list(ontology.items(union)) if union is not None else [expression]
            for cls in classes:
                local_name = str(cls).rsplit("#", 1)[-1].rsplit("/", 1)[-1]
                assert local_name.lower() in normalized, (name, cls, english)


@pytest.mark.parametrize("name", PROPERTY_NAMES)
def test_html_shows_current_labels_and_comments(ontology, html, name):
    article = html.find("article", id=name)
    assert article is not None
    assert article.find("h3").get_text(strip=True) == english_label(name)
    text = " ".join(article.get_text(" ", strip=True).split())
    for predicate in (RDFS.label, RDFS.comment):
        for value in ontology.objects(DEL[name], predicate):
            assert " ".join(str(value).split()) in text


def test_term_catalogue_matches_both_ontology_labels(ontology):
    source = (MODULE / "docs/05_term-catalog.md").read_text(encoding="utf-8")
    document = BeautifulSoup(markdown.markdown(source, extensions=["tables"]), "html.parser")
    tables = [t for t in document.find_all("table") if "English label" in t.get_text()]
    assert len(tables) == 3
    rows = {}
    for table in tables:
        for row in table.find_all("tr")[1:]:
            cells = [cell.get_text(strip=True) for cell in row.find_all("td")]
            assert cells[0] not in rows
            rows[cells[0]] = cells[1:3]
    terms = {
        term
        for kind in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty)
        for term in ontology.subjects(RDF.type, kind)
        if str(term).startswith(str(DEL))
    }
    assert set(rows) == {f"conx-del:{str(term)[len(str(DEL)):]}" for term in terms}
    for compact_name, labels in rows.items():
        term = DEL[compact_name.removeprefix("conx-del:")]
        for label, language in zip(labels, ("de", "en")):
            assert (term, RDFS.label, Literal(label, lang=language)) in ontology


@pytest.mark.parametrize("name,phrases", [
    ("hasContactPerson", ("not to a contact point", "Personal contact points")),
    ("hasDeliveryId", ("adms:Identifier", "not as a literal")),
    ("hasDeliveryNumber", ("adms:Identifier", "not automatically")),
    ("hasOrderLineReference", ("not directly to an order line", "remains optional")),
    ("referencesOrder", ("reference node", "not a required order document")),
    ("hasHandoverEvent", ("planned or actual", "does not confirm")),
    ("hasLocation", ("neither an organization", "does not specify an origin or destination")),
    ("hasWeighing", ("not automatically the weighed object",)),
    ("hasReferenceIssuer", ("not automatically the reference target",)),
])
def test_comments_preserve_important_semantic_distinctions(ontology, name, phrases):
    english = " ".join(str(c) for c in ontology.objects(DEL[name], RDFS.comment)
                       if c.language == "en")
    assert all(phrase in english for phrase in phrases)


def test_all_named_terms_have_consistent_labels_comments_and_shape_names(ontology, shapes, html):
    terms = [(term, kind) for kind in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty)
             for term in ontology.subjects(RDF.type, kind) if str(term).startswith(str(DEL))]
    assert len(terms) == 93
    for term, kind in terms:
        name = str(term)[len(str(DEL)):]
        assert re.fullmatch(r"[A-Z][A-Za-z0-9]*" if kind == OWL.Class else r"[a-z][A-Za-z0-9]*", name)
        expected = english_label(name)
        if kind == OWL.Class:
            expected = expected.capitalize()
        if kind == OWL.DatatypeProperty:
            assert not re.match(r"(?:has|is)[A-Z]", name)
        labels = set(ontology.objects(term, RDFS.label))
        assert len(labels) == 2 and {label.language for label in labels} == {"de", "en"}
        assert Literal(expected, lang="en") in labels, name
        comments = list(ontology.objects(term, RDFS.comment))
        assert {comment.language for comment in comments} == {"de", "en"}, name
        assert all(str(comment).strip() and "\ufffd" not in str(comment) for comment in comments)
        targets = list(shapes.subjects(SH.targetClass if kind == OWL.Class else SH.targetSubjectsOf, term))
        assert len(targets) == 1, name
        assert set(shapes.objects(targets[0], SH.name)) == labels, name
        article = html.find("article", id=name)
        assert article is not None, name
        assert article.find("h3").get_text(strip=True) == expected, name


@pytest.mark.parametrize("name,de,en", [
    ("handoverTime", "Übergabeuhrzeit", "handover time"),
    ("handoverDate", "Übergabedatum", "handover date"),
    ("DeliveryTerms", "Lieferbedingungen", "Delivery terms"),
    ("DeliveryLocation", "Lieferort", "Delivery location"),
    ("HandoverEvent", "Übergabeereignis", "Handover event"),
    ("issueDate", "Ausstellungsdatum", "issue date"),
    ("itemName", "Artikelbezeichnung", "item name"),
    ("sourceDocumentType", "Quelldokumenttyp", "source document type"),
    ("timeZoneOffset", "Zeitzonenversatz", "time zone offset"),
])
def test_source_field_titles_do_not_override_the_term_meaning(ontology, name, de, en):
    assert set(ontology.objects(DEL[name], RDFS.label)) == {
        Literal(de, lang="de"), Literal(en, lang="en")
    }
