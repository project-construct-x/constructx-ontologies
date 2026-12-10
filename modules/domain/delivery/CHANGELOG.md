# Changelog

## Relationship IRI Renames 0.9.0 - 2026-12-10

- Renamed deliveredQuantity, packQuantity, netWeight, grossWeight, tareWeight, referenceIssuer and referenceTarget to hasDeliveredQuantity, hasPackQuantity, hasNetWeight, hasGrossWeight, hasTareWeight, hasReferenceIssuer and hasReferenceTarget. No old aliases or naming exceptions remain in the active Delivery model.
- Updated all affected examples, including MWS and Baresel, property-shape identifiers and paths, validation messages, mapping targets, current documentation and Mermaid diagrams. Regenerated the OntoLens HTML, Turtle download and PDF.
- Removed compatibility exemptions from the naming tests and added regression checks for removed IRIs, current shape targets and mapping provenance.
- Retained the unpublished 0.9.0 draft version. This is a breaking IRI change; existing external data, queries and mappings must adopt the new names as described in the migration guide.
- Preserved domains, ranges, cardinalities, values, units, instance identities, original JSON and spreadsheet sources. Core, Core import versions and historical archives remain unchanged.

## Core Compatibility and Naming Consistency 0.9.0 - 2026-12-08

- Aligned all nine Core ontology imports and eight separately versioned Core shape imports with the current local manifests; updated Delivery metadata and its ontology dependency-lock entries without changing Core files.
- Updated current reference-vocabulary IRIs, contact predicates, document typing and Person mapping targets. hasClientParticipation now requires the existing CommissioningPartyRole, while its established Delivery IRI remains stable.
- Updated all examples, including self-contained MWS and Baresel, and preserved their source JSON, instance identifiers and source values. All 425 spreadsheet rows keep their original cells and XML paths.
- Reviewed all 93 named Delivery terms. Unified bilingual ontology labels, SHACL names and the term catalog; corrected misleading source-derived headings such as handoverTime, issueDate, itemName, sourceDocumentType and timeZoneOffset, and clarified their comments.
- Retained the seven documented nominal relationship IRIs for compatibility. No new aliases, role equivalences, domain/range changes or transport-allocation semantics were introduced.
- Added regression checks for actual Core editions, declared Core term references, authoritative vocabulary excerpts and all class/property annotations. HTML, Turtle download and PDF were regenerated with OntoLens.
- The earlier Core/vocabulary compatibility findings are handled in this follow-up, not retroactively included in the namespace-only migration below.

## Delivery w3id Migration 0.9.0 - 2026-12-08

- Migrated the Delivery ontology, term namespace and version IRI to `https://w3id.org/constructx/delivery`; migrated its SHACL graph and shape namespace to `https://w3id.org/constructx/shapes/delivery/core`.
- Updated examples, mapping targets, Delivery namespace bindings in the feature vocabulary, tests and documentation. Regenerated the module-local OntoLens HTML, source download and PDF.
- Retained draft version 0.9.0 under the new authority. This is an IRI-breaking migration, not an assertion that old and new IRIs are identical; no automatic equivalence axioms were added.
- Preserved local term names, model axioms, constraints, quantities, instance identifiers, source JSON, source-row identifiers, independent vocabulary identities, Core modules and historical archives. Transport allocations remain an undecided proposal.
- The pre-migration check already found invalid examples against the current Core contracts: four fixtures still use older contact-channel and/or postal-address-role references. Those integration issues are separate from this namespace-only change.
- The targeted namespace, documentation and metadata checks pass (212 tests). The wider regression run also exposed stale Core mapping targets, embedded vocabulary excerpts and mismatched import-lock versions; these remain explicit follow-up tasks rather than changes to the namespace migration.
- Local namespace migration does not deploy w3id redirects or publish remote artifacts. Publication routing and deployment remain separate work.

## Location assignment integration - 2026-11-19

- Updated Core imports, source mappings, examples, HTML and PDF for Address 0.2.0 and its location assignments. The Delivery graph remains at its current draft version.

## HTML and PDF refresh 0.9.0 - 2026-11-09

- Regenerated the Delivery HTML reference and source download with the updated local OntoLens tool.
- Added an A4 PDF reference exported from the same HTML, including a landscape ontology graph, contents and internal links; registered and linked the PDF in the module documentation.
- No changes to the ontology, shapes, examples, mappings, vocabulary data or Core modules. Transport allocation remains a discussion proposal, not an implemented model change.

## Real-world example review 0.9.0 - 2026-11-03

- Rechecked LS Baresel and LS MWS against their unchanged JSON sources and the current Delivery/Core contracts. Both Turtle files now start with Delivery, Item, Shipment and TransportStage.
- Replaced local VSO delivery/dispatch-type assignments with deliveryType literals on Delivery, retaining the complete source strings. MWS uses the explicitly named LKW Sattel as its vehicle's transportMeansType; Baresel's Zug remains uninterpreted.
- Removed synthetic sourceLineNumber values absent from both sources. Preserved user-maintained document dates, existing instance IRIs, quantities, roles, contacts and references; no driver, trailer, delivery number or actual delivery date was invented.
- Updated the Baresel mapping and 80-instance inventory, shared example documentation and regression tests. Tests now check the actual QUDT mapping metadata and validate both self-contained files without extra vocabulary data.
- No changes to ontology, shapes, Core, vocabularies or source JSON. OntoLens HTML remains current because its ontology input is unchanged.

## Documentation alignment 0.9.0 - 2026-11-03

- Adopted the existing documentation standard: main package 00-09, numbered supplementary documents 10-17, and a registered supporting diagram.
- Updated English detail pages, standard chapters, metadata, navigation and local links. The German Confluence summary remains the documented publication-language exception.
- Kept historical findings explicitly supplementary and non-normative. Original source values, ontology labels and Turtle examples remain unchanged.
- Repaired and extended documentation tests for structure, artifact registration, local links and anchors, historical markings and Turtle examples. Updated test and vocabulary documentation references to the numbered files.
- Regenerated the module-local OntoLens HTML reference and Turtle download; no Core documentation was regenerated.
- No changes to Core, the Delivery ontology, shapes, example data, mappings or public IRIs; the module remains draft version 0.9.0.

<a id="transportmittelart-090---2026-11-03"></a>
<a id="transportmittelart-090-2026-11-03"></a>

## Transport Means Type 0.9.0 - 2026-11-03

- Added transportMeansType directly to TransportMeans as a data property: 0..1 non-empty xsd:string with bilingual labels and comments. LKW (truck), Anhänger (trailer), Schiff (ship) and Bahn (rail) are examples, not a fixed value list or new classes.
- SHACL checks type, cardinality and subject without domain inference. Stage details, driver assignments and identifiers remain separate.
- Updated the MVP and role examples; the role example contains a truck and trailer as separate means. The conceptual example shows all four types; added tests, Mermaid diagrams and further documentation, and regenerated the OntoLens HTML and Turtle download.
- Core, import versions and real MWS/Baresel examples remain unchanged; no unverified spreadsheet provenance is claimed. Addition to the unpublished 0.9.0 draft.

<a id="transportstatus-090---2026-11-03"></a>
<a id="transportstatus-090-2026-11-03"></a>

## Transport Status 0.9.0 - 2026-11-03

- Added transportStatus directly to TransportStage: an optional data property with range xsd:string and at most one non-empty value; German and English labels and comments.
- Free-text status without a controlled value list, history or transition rules. It is not equated with deliveryStatus and does not imply a delivery date.
- Updated the MVP and role examples, SHACL, tests, conceptual model, Mermaid diagrams and further documentation; regenerated the OntoLens HTML and Turtle download.
- Core, import versions and real MWS/Baresel examples remain unchanged; no unverified spreadsheet provenance is claimed. Addition to the unpublished 0.9.0 draft.

<a id="transporttexte-090---2026-11-03"></a>
<a id="transporttexte-090-2026-11-03"></a>

## Transport Text Fields 0.9.0 - 2026-11-03

- Added travelTime (Fahrzeit / Travel time), distance (Distanz / Distance), transportCycle (Umlauf / Transport cycle) and route (Route) as data properties with domain TransportStage and range xsd:string; each is optional with at most one non-empty text value.
- Direct literals instead of VSO, QuantitativeValue or a separate tour/route structure. No automatic interpretation of units or planned/actual qualifiers, and no unverified spreadsheet provenance.
- Added SHACL subject and value checks, plus positive and negative tests; extended the MVP and role examples with explicitly synthetic transport text.
- Updated the conceptual model, domain decisions, term catalog, shapes, Mermaid diagrams and source analysis; regenerated the OntoLens HTML and Turtle download.
- Core, role vocabularies, import versions and real MWS/Baresel examples remain unchanged. Addition to the unpublished 0.9.0 draft.

<a id="fahrer-und-transportstufenlabel-090---2026-11-03"></a>
<a id="fahrer-und-transportstufenlabel-090-2026-11-03"></a>

## Driver and Transport Stage Label 0.9.0 - 2026-11-03

- Corrected the English class label and shape name to TransportStage; the German label Transportstufe and IRI remain unchanged.
- Added DriverRole separately from PickupPartyRole in the Delivery role vocabulary; this is an explicit domain decision with no claimed spreadsheet source.
- Added hasDriverParticipation with domain TransportStage and range Core Participation. The participation requires DriverRole, a Core Person and the same transport-stage context; reverse role usage is also checked.
- Added hasAssignedTransportMeans to driver participations; an optional, repeatable assignment to transport means of the same stage, not a permanent driver-vehicle assignment.
- Updated the role example, conceptual model, term catalog, shapes, Turtle documentation, Mermaid diagrams and tests; regenerated the OntoLens HTML. Core and real MWS/Baresel examples remain unchanged.

<a id="auftraggeberverbindung-090---2026-11-03"></a>
<a id="auftraggeberverbindung-090-2026-11-03"></a>

## Client Participation Link 0.9.0 - 2026-11-03

- Added hasClientParticipation with domain Delivery and range Core Participation as a subproperty of part:hasParticipation; labels: hat Beteiligung als Auftraggeber / has client participation.
- Reused the existing participation-role:ClientRole. SHACL checks a valid Participation, the client role and the context back-reference to the same delivery; the link remains optional and repeatable.
- Client and buyer remain separate roles. General uses of ClientRole in other contexts, Core and role vocabularies remain unchanged; no invented spreadsheet provenance.
- Updated the role example, conceptual model, term catalog, shape documentation and Mermaid diagrams; extended tests and regenerated the OntoLens HTML. Real MWS and Baresel data remain unchanged.

<a id="redaktionelle-labelbereinigung-090---2026-11-03"></a>
<a id="redaktionelle-labelbereinigung-090-2026-11-03"></a>

## Editorial Label Cleanup 0.9.0 - 2026-11-03

- Reviewed all 36 object properties for consistent German and English relationship labels. Added missing hat/has verbs and aligned inconsistent terms such as handover record with the IRI.
- Clarified comments on quantities, identifiers, reference nodes, contacts, locations and participation contexts; no changes to domain contracts.
- Synchronized property-shape names with ontology labels. Added English labels and the local label convention to the term catalog; corrected the outdated description of has-/is-prefix exceptions.
- Added regression tests for labels, comments, shape names and the HTML reference; regenerated the OntoLens HTML, including the Turtle download.
- IRIs, domains, ranges, validation rules, examples, source mappings and Core remain unchanged.

<a id="entwurfskorrektur-090---2026-11-03"></a>
<a id="entwurfskorrektur-090-2026-11-03"></a>

## Draft Correction 0.9.0 - 2026-11-03

- Added ten property domains and corresponding SHACL subject checks; alternative classes are modeled as OR choices, not as multiple simultaneous domains.
- Anchored hasHandoverEvent on Shipment; timeZoneOffset describes only the source value on Core Address.
- hasReference, description and note remain without a domain; referenceTarget remains without a range. The reasons are documented directly in the T-Box and domain decisions.
- Added positive and negative context checks and regression tests for intentionally open properties; existing examples remain unchanged.
- Updated the term catalog, shape documentation and diagrams; regenerated HTML with OntoLens.
- Correction of the unpublished draft, not a new release. Core and import versions remain unchanged.

## 0.9.0 - 2026-10-27

- Breaking change: module and namespace delivery, prefix conx-del; Delivery describes the delivery and is not a Document.
- Removed DeliveryNoteLine and hasLine; Items are directly under Delivery, with their own quantities, order references and optional weighings.
- Added delivery ID, delivery number, delivery type and status as strings, actual delivery date and a planned time window.
- Added Shipment.transportsItem, unambiguous Item/Shipment membership and time-window checks.
- Retained delivery notes as separate Core Documents; document number and issueDate/issueTime are not reinterpreted as delivery data.
- Migrated all examples and tests, preserved user additions to MWS, and repaired Baresel statement endings; JSON sources remain unchanged.
- Migrated role/feature vocabularies to delivery-role and delivery-feature. Issuer remains a document role.
- Updated spreadsheet target mappings; preserved 425 original rows, source IRIs and XML paths.
- Updated the conceptual model, Mermaid diagrams and references; regenerated the OntoLens HTML.
- Core remains unchanged. Earlier entries describe only the state at their respective revision.

<a id="redaktionelle-korrektur---2026-10-27"></a>
<a id="redaktionelle-korrektur-2026-10-27"></a>

## Editorial Correction - 2026-10-27

- Changed the English label of DeliveryLocation from "Receiving location" to "DeliveryLocation" so that OntoLens displays the class under its technical name. The German label "Empfangsstelle" is retained.
- Regenerated the HTML reference with OntoLens. Class IRI, model structure, shapes and version 0.8.0 remain unchanged.

## 0.8.0 - 2026-10-13

- Mapped LS MWS.json as a self-contained Turtle example covering all 51 source fields; separate weighings, embedded vocabulary values and a QUDT unit, with local VSO features for unresolved information. No changes to the T-Box or source.
- Changed the quantity contract to schema:value (exactly one xsd:decimal) and qudt:hasUnit (exactly one qudt:Unit IRI).
- Applied consistently to deliveredQuantity, packQuantity, netWeight, grossWeight and tareWeight; schema:QuantitativeValue is retained.
- schema:unitCode and schema:unitText are no longer allowed on these quantity values; this is not backward-compatible with existing structured quantities.
- SHACL remains limited to these domain relationships; no changes to Core VSO, other Core modules or external quantity models.
- Registered QUDT as a referenced, not imported dependency; updated spreadsheet provenance for units, leaving original cells unchanged.
- Updated the conceptual model, term catalog, Mermaid diagrams, HTML and migration notes.
- No changes by Codex to example files or example mapping 1630516. The MVP example remains a documented migration case; the user's independent migration of 1630516 is checked with separate unit reference data.

## 0.7.0 - 2026-10-08

- Added issueDate (xsd:date) and reused issueTime (xsd:time), both directly on DeliveryNote with cardinality 0..1 each.
- Added hasDeliveryNoteNumber as a subproperty of adms:identifier; the identifier contract and existing optional cardinality are retained.
- Added hasSupplierParticipation with the existing SupplierRole; nine role links, with Core ontologies and role vocabularies unchanged.
- SHACL checks header data, identifiers and supplier participation without inference; other identifiers and external Supplier contexts remain unaffected.
- Updated spreadsheet rows 8 and 11, preserving original cells and XML paths. Explicitly documented the interpretation of the date in the user example.
- Example 1630516: 82 named instances, 290 triples and the same 50 source fields; replaced two VSO features with direct header values.
- Updated the conceptual model, term catalog, migration recommendation, mappings, examples, Mermaid diagrams and HTML.

## 0.6.0 - 2026-10-07

- Added eight optional has…Participation properties for all Delivery Note roles; no direct actor properties.
- Reused the general reverse link hasParticipation from Participation Core 0.2.0; updated versioned imports and the lock file.
- SHACL checks the target instance, role, allowed source context and context back-reference to the same source without inference.
- Existing instances remain valid without outgoing links; no additional mandatory roles.
- Updated the conceptual model, term catalog, source mapping, Confluence summary, shapes, Turtle examples and Mermaid views.

## 0.5.0 - 2026-10-06

- Added the concrete user example 1630516 with source JSON, field mapping, 88 named instances including the vocabulary values used, and a coverage report; explicitly distinguished local VSO features from model boundaries. T-Box unchanged.
- Implemented the delivery-note MVP: 16 domain classes, 25 object properties and 27 datatype properties.
- No Receipt classes, product profiles or local duplicate models for Core concepts.
- Versioned Core imports and executable domain shapes with offline integration tests.
- Simple references, optional textual weighing, separate quantities, order and order-line references.
- Concrete contact person with a Core contact point; multiple separate Consignments; simple accounting references.
- Preserved 425 catalog rows with original cells and provenance: 422 mappings and 3 exclusions.
- 54 additional features as a separate VSO-compatible reference vocabulary.
- Updated documentation and Mermaid diagrams to reflect the implementation.
- Structural changes from 0.4.1 are not backward-compatible; migration is documented.
- Corrected VSO shape target selection: schema:value alone does not type quantities as VSO states.

<a id="vorangegangener-zielentwurf-050"></a>

## Previous Target Design 0.5.0

### 2026-10-06

- Defined the quantity structure and simple optional weighing in the target model; VSO remains unchanged for additional features.
- Allowed order numbers without further details, different orders per item, and order-line numbers without an order number.
- Planned OrderReference as a distinct domain reference instead of a DocumentReference subclass; no relaxation of Document Core.
- Mapped accounting, location, article and order numbers based on spreadsheet descriptions; preserved original cells in a partial extract.
- Updated diagrams, the term catalog and validation requirements to reflect confirmed decisions.
- Aligned the conceptual model and Mermaid views with Participation, Contact, Document, Identifier and VSO.
- Provided eight evidenced delivery-note roles as a separate reference vocabulary, version 0.1.0.
- Documented source conflicts for receiver, pickup party and issuer party; deferred the unsupported originator proposal.
- Extended the documentation package according to the existing Core documentation standard.
- Added a Core usage example and integration checks.
- T-Box 0.4.1 remains the existing state; its redesign and domain shapes are still pending.

<a id="041---bestehender-integrierter-stand"></a>
<a id="041-bestehender-integrierter-stand"></a>

## 0.4.1 - Existing Integrated State

- Technically integrated baseline ontology; details are in the historical integration analysis and review.
