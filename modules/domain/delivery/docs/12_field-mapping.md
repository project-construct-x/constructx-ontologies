# Delivery: 1Lieferschein Mapping

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Purpose
The mapping dataset connects original 1Lieferschein field names and XML paths to current ontology terms. It is neither an additional domain standard nor a generator for profile sheets.

## 2. Structure and Provenance
425 rows retain field provenance, domain owner, target terms, datatype, unit and MVP cardinality. Original cells and XML paths remain unchanged. Only targets and their explanations were migrated to 0.9. Rows 4, 7 and 352 remain explicitly excluded.

RDF uses `dcterms:source` pointing to named source rows. External Core terms are annotated in the mapping, not by editing Core files. New delivery headers, driver additions and transport text properties derive from modeling decisions and do not claim invented spreadsheet rows.

## 3. Examples
| Row | Source content | Target in 0.9 |
| --- | --- | --- |
| 8 | Delivery-note number | adms:identifier on Core Document |
| 11 / 12 | IssueDate / IssueTime | issueDate / issueTime on Core Document |
| 278 | Delivery-line block | Delivery.hasItem and delivery-specific Item |
| 279 | Line-number label with an order-line XML path | Optional Item.sourceLineNumber or Item.hasOrderLineReference with orderLineNumber, according to evidenced meaning |
| 280 | Delivered quantity | Item.hasDeliveredQuantity |
| 284 | Article | Delivery-specific Item |
| 341 onward | Weighing | Optional Weighing with separate values |

For geodata rows, `conx-addr:hasGeoReference` belongs to the relevant `LocationAssignment`. It accepts at most one geographic reference (IRI or blank node). Unresolved source text uses the separate reference fallback.

The current Core targets are usesContactChannel and hasContactURI for contact methods, isCitizenOf for evidenced citizenship, and hasGenderClassification only for an explicitly compatible gender classification. An ambiguous GenderCode is not automatically interpreted as gender identity or human-sex classification; its unresolved source value remains referenceText. The source cells, spellings and XML paths are not corrected or normalized by the ontology-label cleanup.

Row 279 contains a genuine source conflict: the label names the delivery line, but the XML path names OrderLineReference. The mapping keeps both possible targets separate and does not infer a mandatory sourceLineNumber. It is optional (0..1); an OrderLineReference, when present, requires its own orderLineNumber.

## 4. Mapping Limits
XML paths are provenance, not an executable importer. Ambiguous numbers remain references. Equal values do not justify merging source fields. The [Baresel mapping](../mappings/lieferschein-1630516.json) covers 50 JSON fields; MWS has 51 field checks. Original JSON files remain unchanged.

## 5. Real-World Examples
The [Baresel](<../examples/LS Baresel.ttl>) and [MWS](<../examples/LS MWS.ttl>) files start with their Delivery, Item, Shipment and TransportStage. Each delivery links its original note as a separate Core Document and retains the buyer and supplier participation links. Used vocabulary individuals and the QUDT unit are explicitly included. Existing instance IRIs are preserved, including their historical `delivery-note` path segment; domain terms use `delivery#`.

| Source example | Current mapping and limits |
| --- | --- |
| Baresel: 28.08 t of recycled material | `transport.lieferart` becomes `Delivery.deliveryType "Zug"`. No rail/truck/trailer type is inferred. Carrier is the explicitly named Baisch organization. The existing approved issueDate/issueTime interpretation is retained. All 50 fields are accounted for, including three omitted nulls; see the [full inventory](13_example-1630516.md). |
| MWS: 27.460 t of asphalt | The full `lieferauftrag.versandart` string becomes `Delivery.deliveryType "Ab Werk / LKW Sattel"`. The explicitly named `"LKW Sattel"` is also assigned to the single vehicle as `transportMeansType`. This is an example-specific interpretation, not a general parser. No separate trailer or Incoterms code is invented. All 51 fields remain covered. |

MWS gross and tare remain separate weighings with their own timestamps, scales and receipt references; net is a separate result without an invented measurement time. The additional material text `"2.088,480 t"` is not the delivered quantity. Warenausgang remains a VSO date on Shipment; the user-maintained issueDate on the note is preserved as an independent assertion, not derived from that date. Equal customer/carrier numbers do not establish the carrier's identity. `"MKR"` remains an unresolved weigher code.

Both sources lack a line number, so the old synthetic `sourceLineNumber "1"` is omitted. No delivery number, actual delivery date, status, transport-stage text or driver identity is invented. Signature flags remain statements about the source document, not named participants or proof of delivery. Additional fields without a dedicated domain property continue to use local VSO definitions.
