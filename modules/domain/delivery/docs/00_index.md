# Delivery: Documentation

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Overview
Version 0.9.0 separates the delivery, its contents, shipment and documentary evidence. The active module and namespace are `delivery`. This package adopts the [documentation standard](../../../core/DOCUMENTATION.md), with numbered entry points and registered supplementary documents.

The current term namespace is `https://w3id.org/constructx/delivery#`, with
prefix `conx-del`. See the [w3id migration notes](14_migration-0.9.md#6-delivery-namespace-migration-to-w3id)
for graph identifiers, instance migration and the separate publication step.

## 2. Introduction for Nontechnical Readers
Start with the [Confluence summary](09_confluence-overview.md) and [Conceptual Model](03_concept-model.md).
A delivery brings material to a site; the material, transport, participants and delivery-note document are separate resources.

**Publication-language exception:** `09_confluence-overview.md` remains in German. Detailed documents, navigation, headings and the changelog are in English. German and English ontology labels are preserved. Original source strings and Turtle example values retain their original language; English explanations clarify their meaning where needed. Historical changelog entries are translated without changing the revisions they describe.

## 3. Documentation Package
| Document | Purpose |
| --- | --- |
| [00 Documentation index](00_index.md) | Reading order and package navigation |
| [01 Source Analysis](01_source-analysis.md) | Evidence, original values and interpretation limits |
| [02 Scope and Competency Questions](02_scope-and-competency-questions.md) | Supported questions and exclusions |
| [03 Conceptual Model](03_concept-model.md) | Delivery, logistics and executable Turtle examples |
| [04 Module Boundaries](04_module-boundaries.md) | Domain ownership and Construct-X Core module reuse |
| [05 Term Catalog](05_term-catalog.md) | Classes, properties, labels, domains and ranges |
| [06 Validation Requirements](06_shacl-requirements.md) | Validation rules and their limits |
| [07 Shape Reference](07_core-shapes.md) | Executable domain SHACL contracts |
| [08 Concept Diagram](08_concept-diagram.md) | Overview and a reading example |
| [09 Confluence summary](09_confluence-overview.md) | German publication source |
| [Detailed diagrams](diagrams/delivery-concept-model.md) | Supporting logistics, roles and transport views |

## 4. Technical Artifacts
[Ontology](../ontology/conx-del.ttl), [SHACL](../shapes/conx-del-core.shacl.ttl), [HTML reference](delivery.html), [PDF reference](delivery.pdf), [module metadata](../module.yaml).
OntoLens generates the HTML reference from the T-Box; conceptual diagrams live in Markdown.
Delivery and its shape graph use w3id IRIs, as do the imported Core modules. Ontology and shape versions are pinned independently; see the [tested Core editions](04_module-boundaries.md#5-tested-core-editions). The [versioning guide](../../../../docs/architecture/versioning.md) describes immutable Turtle targets and proposed w3id redirects. HTML and PDF include the 10 December 2026 [relationship IRI renames](14_migration-0.9.md#8-relationship-iri-renames), with no legacy aliases or naming exceptions, and the ontology graph on a separate PDF landscape page. The Delivery ontology remains unpublished draft version 0.9.0.
The four intentionally open domain/range declarations and their OntoLens warnings are explained in [Domain Decisions](11_domain-decisions.md#5-intentionally-open-properties).

## 5. Examples and Tests
[Minimal](../examples/minimal.ttl), [delivery header](../examples/delivery-header.ttl), [MVP](../examples/delivery-mvp.ttl), [all roles](../examples/all-role-participations.ttl), [Core integration](../examples/core-integration.ttl), [LS MWS](<../examples/LS MWS.ttl>), [LS Baresel](<../examples/LS Baresel.ttl>).
Regression tests: `tests/test_delivery_*.py`. The original [MWS JSON](<../examples/LS MWS.json>) and [Baresel JSON](<../examples/LS Baresel.json>) remain unchanged. Documentation tests cover structure, registration, local links and anchors, examples and historical markings.

## 6. Additional Documents
| Document | Purpose and status |
| --- | --- |
| [10 Roles and Context](10_delivery-roles.md) | Current role navigation and examples |
| [11 Domain Decisions](11_domain-decisions.md) | Current simplifications and intentional open declarations |
| [12 1Lieferschein Mapping](12_field-mapping.md) | Current target mapping and source preservation |
| [13 Baresel Mapping](13_example-1630516.md) | Current example interpretation and complete instance inventory |
| [14 Migration 0.9](14_migration-0.9.md) | Migration from the document model to Delivery |
| [15 Review Report](15_review-report.md) | Historical, supplementary, non-normative findings for 0.4.1 |
| [16 Integration Analysis](16_integration-analysis.md) | Historical, supplementary, non-normative integration record |
| [17 Migration 0.5](17_migration-0.5.md) | Historical, supplementary, non-normative earlier migration |

[Changelog](../CHANGELOG.md) records changes. The [original decision-source extract](decision-source-extract.json) preserves source conflicts and original cells.
