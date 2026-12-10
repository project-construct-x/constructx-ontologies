# Delivery: Source Analysis

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 3 November 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Sources and Limits
The evidence remains `1Lieferschein Information Fields 1.02.xlsx`, the existing example mappings and approved modeling decisions. All 425 catalog rows, numbered 2 through 426, retain their five original cells, including whitespace and nulls, in [JSON](../mappings/one-delivery-note-fields.json) and [RDF](../mappings/one-delivery-note-fields.ttl).

The source namespace `https://www.construct-x.org/source/delivery-note/1ls-1.02#` deliberately remains unchanged: it identifies the original catalog, not the new domain ontology. Original 1Lieferschein names remain in source annotations and, where appropriate, term labels. New delivery header fields do not claim invented spreadsheet provenance.

DriverRole, hasDriverParticipation and hasAssignedTransportMeans are approved additions of 3 November 2026, not asserted spreadsheet mappings. The eight previously sourced roles and all 425 original rows remain unchanged. The synthetic role example uses a named person and stage context; unreadable names or signatures in MWS/Baresel do not justify invented driver identities.

Object properties use readable relationship labels matching their IRIs, such as `has contact person`, instead of the original field heading `Contact Person`. Source labels, descriptions, IRIs and XML paths are preserved at source rows. See the [label convention](05_term-catalog.md#7-consistent-labels-and-comments).

Travel time (`travelTime`), distance (`distance`), transport cycle (`transportCycle`), route (`route`) and transport status (`transportStatus`) were approved as simple stage texts on 3 November 2026. No unverified spreadsheet row or XML mapping is added. Synthetic MVP and role-example values are not facts inferred from MWS or Baresel; in particular, a delivery note or signature does not prove a transport status.

`transportMeansType` is another approved addition of 3 November 2026. LKW, Anhänger, Schiff and Bahn are example text values, not claimed Excel sources or new XML mappings. No vehicle type is inferred from a license plate or ambiguous source wording in the real examples.

## 2. Document and Delivery
IssueDate and IssueTime are source statements about the document. Document numbers do not silently become delivery numbers. Migration creates a new Delivery instance while the existing note remains a Construct-X Core module Document. Former 1Lieferschein profiles do not become ontology profiles.

## 3. Source Examples
MWS: L61AA0045582 remains the document number; goods issue remains a separate source feature. The user-added issueDate 2026-08-11 remains on the document. Three weighings and the delivered quantity stay separate.

Baresel: 1630516 remains the document number. The previously approved interpretation of 2026-06-10 and 15:51 as issue date/time remains intact. An actual delivery date is not invented from them. Incomplete Turtle statement endings were repaired without restoring deleted user content or reinterpreting data.

## 4. History
The [review](15_review-report.md), [integration analysis](16_integration-analysis.md) and [migration 0.5](17_migration-0.5.md) describe historical states, not the 0.9 contract. The current contract is described in the [Conceptual Model](03_concept-model.md) and [Shape Reference](07_core-shapes.md).
