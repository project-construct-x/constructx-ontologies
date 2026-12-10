"""QUDT units are required only for the five delivery-note quantity relations."""

import json
import re

import pytest
from pyshacl import validate
from rdflib import BNode, Graph, Literal, OWL, RDF, RDFS, SH, XSD

from test_delivery_mvp import (
    DN, EX, MODULE, QUDT, SCHEMA, UNIT, VSO, check, contracts, example, mvp_fixture,
)


RELATIONS = {
    "hasDeliveredQuantity": "Item",
    "hasPackQuantity": "Item",
    "hasNetWeight": "Weighing",
    "hasGrossWeight": "Weighing",
    "hasTareWeight": "Weighing",
}


def quantity_data(relation, blank=False):
    data = Graph()
    data.add((EX.owner, RDF.type, DN[RELATIONS[relation]]))
    if RELATIONS[relation] == "Item":
        data.add((EX.delivery, RDF.type, DN.Delivery))
        data.add((EX.delivery, DN.hasItem, EX.owner))
    quantity = BNode() if blank else EX.quantity
    data.add((EX.owner, DN[relation], quantity))
    data.add((quantity, RDF.type, SCHEMA.QuantitativeValue))
    data.add((quantity, SCHEMA.value, Literal("41.58", datatype=XSD.decimal)))
    data.add((quantity, QUDT.hasUnit, UNIT.TONNE))
    data.add((UNIT.TONNE, RDF.type, QUDT.Unit))
    return data, quantity


@pytest.mark.parametrize("relation", RELATIONS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("blank", [False, True])
def test_all_five_relations_support_the_shared_qudt_contract(relation, inference, blank):
    data, quantity = quantity_data(relation, blank)
    ontology, shapes, _ = contracts()
    conforms, _, report = validate(data, ont_graph=ontology, shacl_graph=shapes,
                                  inference=inference, do_owl_imports=False)
    assert conforms, report
    assert data.value(quantity, SCHEMA.value) == Literal("41.58", datatype=XSD.decimal)
    assert (quantity, RDF.type, VSO.PropertyState) not in data


@pytest.mark.parametrize("relation", RELATIONS)
@pytest.mark.parametrize("defect", [
    "missing-unit", "two-units", "literal-unit", "blank-unit", "untyped-unit",
    "unitCode-only", "unitText-only", "parallel-unitCode", "parallel-unitText",
    "missing-value", "two-values", "string-value", "untyped-quantity",
])
def test_invalid_quantities_are_rejected_at_the_relevant_path(relation, defect):
    data, quantity = quantity_data(relation)
    path = QUDT.hasUnit
    if defect == "missing-unit":
        data.remove((quantity, QUDT.hasUnit, None))
    elif defect == "two-units":
        data.add((quantity, QUDT.hasUnit, UNIT.KiloGM))
        data.add((UNIT.KiloGM, RDF.type, QUDT.Unit))
    elif defect == "literal-unit":
        data.set((quantity, QUDT.hasUnit, Literal(str(UNIT.TONNE), datatype=XSD.anyURI)))
    elif defect == "blank-unit":
        unit = BNode()
        data.set((quantity, QUDT.hasUnit, unit))
        data.add((unit, RDF.type, QUDT.Unit))
    elif defect == "untyped-unit":
        data.remove((UNIT.TONNE, RDF.type, QUDT.Unit))
    elif defect in ("unitCode-only", "unitText-only", "parallel-unitCode", "parallel-unitText"):
        path = SCHEMA.unitCode if "unitCode" in defect else SCHEMA.unitText
        if defect.endswith("-only"):
            data.remove((quantity, QUDT.hasUnit, None))
        data.add((quantity, path, UNIT.TONNE if path == SCHEMA.unitCode else Literal("t")))
    elif defect == "missing-value":
        path = SCHEMA.value
        data.remove((quantity, path, None))
    elif defect == "two-values":
        path = SCHEMA.value
        data.add((quantity, path, Literal("42.0", datatype=XSD.decimal)))
    elif defect == "string-value":
        path = SCHEMA.value
        data.set((quantity, path, Literal("41.58")))
    elif defect == "untyped-quantity":
        path = DN[relation]
        data.remove((quantity, RDF.type, SCHEMA.QuantitativeValue))
    conforms, results, report = check(data)
    assert not conforms, report
    assert path in set(results.objects(None, SH.resultPath)), report


def test_current_mvp_fixture_validates_without_changing_the_example():
    before = (MODULE / "examples/delivery-mvp.ttl").read_bytes()
    data = mvp_fixture()
    conforms, _, report = check(data)
    assert conforms, report
    assert data.value(EX.amount, QUDT.hasUnit) == UNIT.M3
    assert data.value(EX.weight, QUDT.hasUnit) == UNIT.KiloGM
    assert (MODULE / "examples/delivery-mvp.ttl").read_bytes() == before


def test_migrated_mvp_has_no_legacy_unit_gap():
    conforms, results, report = check(example())
    assert conforms, report
    assert not list(results.objects(None, SH.resultPath))


def test_unit_resources_can_be_loaded_as_separate_reference_data():
    data, quantity = quantity_data("hasGrossWeight")
    data.remove((UNIT.TONNE, RDF.type, QUDT.Unit))
    reference = Graph()
    reference.add((UNIT.TONNE, RDF.type, QUDT.Unit))
    conforms, _, report = check(data + reference)
    assert conforms, report
    # Local, explicitly defined units are also allowed; no invented whitelist.
    data.set((quantity, QUDT.hasUnit, EX.local_unit))
    data.add((EX.local_unit, RDF.type, QUDT.Unit))
    conforms, _, report = check(data)
    assert conforms, report


def test_other_quantitative_values_and_vso_states_are_not_retargeted():
    data = mvp_fixture()
    data.add((EX.other_quantity, RDF.type, SCHEMA.QuantitativeValue))
    data.add((EX.other_quantity, SCHEMA.unitText, Literal("outside delivery-note quantities")))
    data.add((EX.other_quantity, SCHEMA.value, Literal(1)))
    data.add((EX.other_quantity, QUDT.hasUnit, EX.untyped_foreign_unit))
    conforms, _, report = check(data)
    assert conforms, report
    assert list(data.objects(EX["strength-value"], VSO.hasUsedUnit))
    assert not list(data.objects(EX["strength-value"], QUDT.hasUnit))


def test_quantity_ranges_and_excel_cells_keep_the_existing_model():
    ontology, _, _ = contracts()
    for relation in RELATIONS:
        assert (DN[relation], RDFS.range, SCHEMA.QuantitativeValue) in ontology
    assert not list(ontology.triples((QUDT.hasUnit, RDF.type, OWL.ObjectProperty)))
    mapping = json.loads((MODULE / "mappings/one-delivery-note-fields.json").read_text(encoding="utf-8"))
    rows = {r["row"]: r for r in mapping["rows"]}
    for number in (281, 347):
        assert rows[number]["targets"][:2] == ["qudt:hasUnit", "qudt:Unit"]
        assert rows[number]["datatype"] == "IRI (qudt:Unit)"
    assert rows[281]["cells"][4].endswith("/cbc:PackQuantity")
    assert rows[347]["cells"][4].endswith("/cbc:Note")


def test_documented_quantity_example_validates():
    text = (MODULE / "docs/03_concept-model.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```turtle\s*\n(.*?)```", text, re.DOTALL)
    assert blocks
    for block in blocks:
        conforms, _, report = check(Graph().parse(data=block, format="turtle"))
        assert conforms, report
