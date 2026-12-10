# Migration from Delivery Note 0.8 to Delivery 0.9

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Breaking Change
Module directory `modules/domain/delivery`; ontology `https://w3id.org/constructx/delivery`; version IRI `https://w3id.org/constructx/delivery/0.9.0`; namespace `https://w3id.org/constructx/delivery#`; prefix `conx-del`. The shape graph version is `https://w3id.org/constructx/shapes/delivery/core/0.9.0`. Role and feature vocabularies are named delivery-role and delivery-feature.

This is not global search-and-replace in instance data. DeliveryNote was a document; Delivery is not. They are neither equivalent classes nor related by owl:sameAs. Existing document IRIs retain their identity.

## 2. Migration Table
| Previous model | Current model |
| --- | --- |
| DeliveryNote | Separate new Delivery; existing note becomes Core Document |
| DeliveryNoteLine / hasLine | Removed; Delivery.hasItem points directly to Item |
| Line quantity, weighing and order reference | Attached to the delivery-specific Item |
| lineNumber | Optional sourceLineNumber on Item |
| hasDeliveryNoteNumber | adms:identifier on Core Document |
| issueDate / issueTime | Remain document fields; domain is now Core Document |
| Buyer/Seller/Shipper/Receiver/Supplier in note context | Delivery context |
| Issuer in note context | Core Document context |
| Shipment without explicit contents | transportsItem for known Items of the same delivery |
| Structured schema:unitText/unitCode | qudt:hasUnit with explicitly typed unit IRI |

## 3. New Header Fields
hasDeliveryId and hasDeliveryNumber point to Identifiers. deliveryType and deliveryStatus are strings; deliveryDate is an actual date; deliveryWindowStart/End describe a planned time window. During source migration, supply these only when their meaning is evidenced.

## 4. Example and Preservation
MWS and Baresel retain document numbers, source values, actors, identifiers, addresses and weighing information. Former note IRIs remain Document instances; new `ex:delivery` nodes link Items and Shipments. The 3 November 2026 example review removed synthetic sourceLineNumber values: this optional property is omitted when no source line number is supplied. Delivery/dispatch type now uses deliveryType directly; the [example mapping](12_field-mapping.md#5-real-world-examples) records the source-specific interpretations.

Original JSON files remain byte-identical. Spreadsheet cells and source IRIs remain unchanged. Incomplete Baresel Turtle statements were repaired without restoring removed source comments. Core files and imported Core versions remain unchanged.

## 5. Verification and Repeatability
Tests: `tests/test_delivery_*.py`. Regenerate HTML only for Delivery through OntoLens, not through an all-Core rebuild. This migration is a deliberate one-time version change, not a production XML importer. Historical reports remain supplementary and non-normative. Later optional driver and transport additions are described in the [Conceptual Model](03_concept-model.md).

## 6. Delivery Namespace Migration to w3id

On 8 December 2026, the current Delivery draft moved to the project w3id
authority. This namespace migration is separate from the earlier change in
meaning from DeliveryNote to Delivery. Draft version 0.9.0 is retained, but
the graph and term IRIs change:

| Resource | Previous IRI | Current IRI |
| --- | --- | --- |
| Ontology | `https://www.construct-x.org/ontology/delivery` | `https://w3id.org/constructx/delivery` |
| Ontology version | `https://www.construct-x.org/ontology/delivery/0.9.0` | `https://w3id.org/constructx/delivery/0.9.0` |
| Term namespace | `https://www.construct-x.org/ontology/delivery#` | `https://w3id.org/constructx/delivery#` |
| Shape graph | `https://www.construct-x.org/shapes/delivery/core` | `https://w3id.org/constructx/shapes/delivery/core` |
| Shape version | `https://www.construct-x.org/shapes/delivery/core/0.9.0` | `https://w3id.org/constructx/shapes/delivery/core/0.9.0` |
| Shape namespace | `https://www.construct-x.org/shapes/delivery/core#` | `https://w3id.org/constructx/shapes/delivery/core#` |

For example, the class IRI ending in `delivery#Item` now uses the w3id
authority. Its local name, definition and constraints remain the same.
Update RDF references, SPARQL prefixes and full-IRI queries, and mapping
targets together. In RDF these are different IRIs, so existing instance
graphs need migration; no equivalence or redirect is inferred automatically.

Preserve instance identifiers, literal source values, spreadsheet provenance,
the legacy delivery-note namespace, delivery-role and delivery-feature
vocabulary identities, and the historical archive. Core imports and files
are unchanged by this migration. Network import-lock entries do not change:
Delivery's imported dependencies are the same, and the lock contains no
Delivery graph entry to rename.

The HTML and PDF describe the new namespace. This local change does not
publish the artifacts or deploy remote w3id redirects. The current publication
preparation command selects Core modules only; Delivery publication needs a
separate routing/deployment step before its w3id URLs can be advertised as
resolvable representations.

## 7. Core Compatibility and Naming Cleanup

The 8 December 2026 follow-up aligns Delivery with the current local Core and
reference datasets without editing Core. Ontology and shape versions are pinned
separately in the [tested edition table](04_module-boundaries.md#5-tested-core-editions).
The import lock now records the ontology editions used by Delivery.

| Previous reference | Current reference |
| --- | --- |
| contact:contactChannel | contact:usesContactChannel |
| contact:contactURI | contact:hasContactURI |
| contact:contactUsage / contactPurpose | contact:hasContactUsage / hasContactPurpose |
| doc:documentType | doc:hasDocumentType |
| person:citizenship | person:isCitizenOf |
| person:gender | person:hasGenderClassification, only with evidenced compatible meaning |
| Legacy participation-role:ClientRole | w3id participation-role:CommissioningPartyRole |
| Legacy address-role, contact-channel/purpose/usage and document-type IRIs | Current w3id reference-vocabulary IRIs |

hasClientParticipation keeps its established Delivery IRI but requires the
current CommissioningPartyRole (Auftraggeber), not BuyerRole. The independent
delivery-role and delivery-feature vocabulary identities remain unchanged.
No parallel roles or equivalent-property aliases are introduced.

All 93 named Delivery terms have bilingual, aligned ontology labels and SHACL
names. English labels are readable phrases, not pasted spreadsheet headings.
The seven nominal relationship IRIs initially retained during that cleanup
have since been replaced by the relationship names in section 8 below.
In particular, handoverTime is handover time / Übergabeuhrzeit; the original
shipper-to-carrier heading remains in source row 354. Comments distinguish
document issuance, delivery dates, handover dates and times, names, descriptions,
business-document types and time zone offsets.

The original JSON and all 425 spreadsheet rows retain their source values.
Examples, including self-contained MWS and Baresel, use current reference
individuals. Mapping targets and explanatory cardinalities follow the actual
contracts; ambiguous source classifications remain unresolved references.
No transport-allocation model or new Delivery/Shipment semantics is introduced.

## 8. Relationship IRI Renames

On 10 December 2026, the seven remaining nominal object-property names were
replaced with relationship phrases. The active Delivery model has no naming
exceptions or legacy aliases. The unpublished draft remains 0.9.0; this is an
IRI-breaking revision of that draft, not a compatible change to published data.
The namespace remains `https://w3id.org/constructx/delivery#`.

| Removed local name | Current local name |
| --- | --- |
| `deliveredQuantity` | `hasDeliveredQuantity` |
| `packQuantity` | `hasPackQuantity` |
| `netWeight` | `hasNetWeight` |
| `grossWeight` | `hasGrossWeight` |
| `tareWeight` | `hasTareWeight` |
| `referenceIssuer` | `hasReferenceIssuer` |
| `referenceTarget` | `hasReferenceTarget` |

For each row, replace the full property IRI in RDF data, SPARQL queries and
mapping targets. The corresponding property-shape local names change in
`https://w3id.org/constructx/shapes/delivery/core#` as well. There are no
owl:equivalentProperty or deprecated-property declarations for the old names.
An old predicate is not automatically recognized by the new shapes; external
instance data must be migrated explicitly before validation.

Item still points to schema:QuantitativeValue through hasDeliveredQuantity
and hasPackQuantity; Weighing does so through hasNetWeight, hasGrossWeight
and hasTareWeight. Values use schema:value and qudt:hasUnit as before.
Reference still links its issuing Agent through hasReferenceIssuer and an
optional resource through hasReferenceTarget. Domains, ranges, cardinalities,
source annotations, instance identities and quantity values are unchanged.
The deliberately open range of hasReferenceTarget is not a naming exception.

The active examples, executable shapes, JSON/Turtle mapping targets, tests,
Mermaid diagrams and OntoLens HTML/PDF use the new names. Original JSON,
spreadsheet cells, XML source paths, historical reports and archives remain
unchanged. Core modules and their imports are unchanged. The verbs in
referencesOrder and transportsItem already describe relationships and remain
valid under the naming convention without compatibility exceptions.
