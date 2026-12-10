import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest
import yaml
from rdflib import Graph, Literal, Namespace, RDF, SKOS

from documentation_checks import (
    broken_local_links,
    documentation_files,
    module_artifacts,
    rendered_document,
)
from test_delivery_mvp import check

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/domain/delivery"
DOCUMENTS = sorted(MODULE.glob("docs/**/*.md"))


def test_registered_documentation_exists() -> None:
    for path in documentation_files(MODULE):
        assert path.is_file(), path
        assert path.stat().st_size, f"Empty documentation file: {path}"


def test_documentation_is_linked_from_index() -> None:
    index_path = MODULE / module_artifacts(MODULE)["documentation"]
    linked = {
        (index_path.parent / unquote(urlsplit(link["href"]).path)).resolve()
        for link in rendered_document(index_path).select("a[href]")
    }
    for file in DOCUMENTS:
        if file.resolve() != index_path.resolve():
            assert file.resolve() in linked, file


def test_documentation_links_resolve() -> None:
    files = [MODULE / "README.md", MODULE / "CHANGELOG.md", *DOCUMENTS,
             ROOT / "datasets/reference/vocabularies/delivery-role/README.md"]
    assert not (errors := broken_local_links(files)), errors


def test_confluence_links_are_absolute_publication_targets():
    links = {a["href"] for a in rendered_document(MODULE / "docs/09_confluence-overview.md").select("a[href]")}
    assert links and all(urlsplit(link).scheme == "https" for link in links)
    metadata = yaml.safe_load((MODULE / "module.yaml").read_text(encoding="utf-8-sig"))
    assert metadata["version_iri"] in links
    assert metadata["shape_sets"]["core"]["version_iri"] in links
    assert "https://project-construct-x.github.io/constructx-ontologies/modules/domain/delivery/docs/delivery.html" in links


@pytest.mark.parametrize("file,block", [
    pytest.param(file, block, id=f"{file.name}-{index + 1}")
    for file in DOCUMENTS
    for index, block in enumerate(re.findall(
        r"```turtle\s*\n(.*?)```", file.read_text(encoding="utf-8"), re.DOTALL))
])
def test_documentation_turtle_examples_validate(file: Path, block: str) -> None:
    graph = Graph().parse(data=block, format="turtle")
    conforms, _, report = check(graph)
    assert conforms, (file, report)


def test_decision_sources_preserve_original_cells_and_conflicts() -> None:
    metadata = yaml.safe_load((MODULE / "module.yaml").read_text(encoding="utf-8-sig"))
    source = MODULE / metadata["artifacts"]["decision_source_extract"]
    extract = json.loads(source.read_text(encoding="utf-8"))
    assert extract["sheet"] == "Catalogue 1LS PRO 1.0"
    rows = {row["row"]: row["cells"] for row in extract["rows"]}
    assert len(rows) == len(extract["rows"])
    assert all(len(cells) == len(extract["columns"]) == 5 for cells in rows.values())
    assert rows[137][0].endswith(" ")
    assert rows[9][2] is None
    assert rows[281][4].endswith("/cbc:PackQuantity")
    assert rows[279][4].endswith("/cac:OrderLineReference")
    assert rows[343][0] == rows[346][0]
    assert rows[343][1] != rows[346][1]


def test_target_example_covers_optional_weighing_and_number_only_orders() -> None:
    text = (MODULE / "docs/11_domain-decisions.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```turtle\s*\n(.*?)```", text, re.DOTALL)
    assert blocks
    for block in blocks:
        Graph().parse(data=block, format="turtle")
    graph = Graph().parse(MODULE / "examples/delivery-mvp.ttl", format="turtle")
    dn = Namespace("https://w3id.org/constructx/delivery#")
    doc = Namespace("https://w3id.org/constructx/document#")
    ex = Namespace("https://example.org/delivery-note-mvp/")
    adms = Namespace("http://www.w3.org/ns/adms#")
    schema = Namespace("https://schema.org/")
    assert graph.value(ex.item1, dn.hasOrderReference) == ex.order1
    assert graph.value(ex.item2, dn.hasOrderReference) == ex.order2
    for order, number in ((ex.order1, "004711"), (ex.order2, "009922")):
        identifier = graph.value(order, adms.identifier)
        assert graph.value(identifier, SKOS.notation) == Literal(number)
        assert (order, RDF.type, doc.DocumentReference) not in graph
        assert not list(graph.objects(order, doc.hasDocumentReference))
    line_reference = graph.value(ex.item3, dn.hasOrderLineReference)
    assert graph.value(line_reference, dn.orderLineNumber) == Literal("020")
    assert not list(graph.objects(line_reference, dn.referencesOrder))
    assert graph.value(ex.item1, dn.hasWeighing) == ex.weighing
    assert not list(graph.objects(ex.item2, dn.hasWeighing))
    assert not list(graph.objects(ex.item3, dn.hasWeighing))
    assert not list(graph.objects(ex.weighing, dn.hasGrossWeight))
    assert not list(graph.objects(ex.weighing, dn.hasTareWeight))
    amount = graph.value(ex.item1, dn.hasDeliveredQuantity)
    weight = graph.value(ex.weighing, dn.hasNetWeight)
    assert amount != weight
    assert graph.value(amount, Namespace("http://qudt.org/schema/qudt/").hasUnit) == Namespace("http://qudt.org/vocab/unit/").M3
    assert graph.value(weight, Namespace("http://qudt.org/schema/qudt/").hasUnit) == Namespace("http://qudt.org/vocab/unit/").KiloGM
