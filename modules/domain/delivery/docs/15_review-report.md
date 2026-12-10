# Delivery Note Ontology Review Report

**Status:** Historical, supplementary and non-normative
**Version:** 0.4.1
**As of:** Original 0.4.1 record; documentation reorganized 3 November 2026
**Scope:** Historical domain/delivery-note integration

This preserves the findings and references of the original 0.4.1 analysis. They are not the current Delivery 0.9.0 contract. Current references: [Conceptual Model](03_concept-model.md), [Source Analysis](01_source-analysis.md) and [Migration 0.9](14_migration-0.9.md).

Reviewed file: `modules/domain/delivery-note/ontology/conx-dn.ttl`

Review date: 2026-08-11

## 1. Scope

This review covers the integrated 1Lieferschein / Delivery Note domain ontology after technical alignment to the Construct-X namespace concept.

Checked aspects:

- RDF/Turtle parseability
- Construct-X namespace and prefix conventions
- OWL declaration consistency
- T-Box / A-Box separation
- local naming conventions
- imported and referenced external vocabularies
- obvious documentation and data-quality issues

## 2. Executive Summary

The ontology is syntactically valid Turtle and is aligned to the Construct-X public IRI pattern:

- Ontology IRI: `https://www.construct-x.org/ontology/delivery-note`
- Namespace: `https://www.construct-x.org/ontology/delivery-note#`
- Version IRI: `https://www.construct-x.org/ontology/delivery-note/0.4.1`
- Prefix: `conx-dn`

Current graph statistics:

- 1768 triples
- 36 named OWL classes
- 40 OWL object properties
- 69 OWL datatype properties
- 5 local annotation properties
- 64 local named individuals
- 4 declared `owl:imports`

The main blockers before using this as a stable public ontology are undeclared local terms, mixed annotation/datatype property declarations, and the mixture of T-Box with controlled A-Box reference data.

## 3. Findings

### P1 - Local Construct-X Terms Are Used Without Declarations

Several local `conx-dn:` resources are used in axioms but are not declared with an explicit `rdf:type`.

Affected terms:

- `conx-dn:street`
- `conx-dn:sellerSiteNumber`
- `conx-dn:Weighing`
- `conx-dn:PostalAddress`
- `conx-dn:DeliveryLine`
- `conx-dn:Recipient`

Evidence:

- `conx-dn:street` is used in an `owl:onProperty` restriction at `conx-dn.ttl:124`, but no property declaration exists.
- `conx-dn:sellerSiteNumber` is used in an `owl:onProperty` restriction at `conx-dn.ttl:1044`, but no property declaration exists.
- `conx-dn:Weighing` has subclass restrictions from `conx-dn.ttl:1258`, but is not typed as `owl:Class`.
- `conx-dn:PostalAddress` is used as `rdfs:domain`, for example at `conx-dn.ttl:1364`, but is not typed as `owl:Class`.
- `conx-dn:DeliveryLine` is used as `rdfs:domain` at `conx-dn.ttl:1458`, but is not typed as `owl:Class`.
- `conx-dn:Recipient` is used as `rdfs:domain` at `conx-dn.ttl:2091`, but is not typed as `owl:Class`.

Impact:

Consumers that rely on explicit OWL declarations may miss these resources completely, or treat them inconsistently. This also makes generated documentation and SHACL shape generation unreliable.

Recommendation:

Decide whether these are intended new terms or naming mistakes. Likely candidates to review:

- `DeliveryLine` vs existing `DeliveryNoteLine`
- `Recipient` vs existing `Receiver`
- `PostalAddress` vs existing `Address`
- `street` vs existing `streetName` and uppercase `Street`

After the intended terms are confirmed, add explicit declarations or migrate references to the correct existing terms.

### P1 - Some Properties Are Declared As Both DatatypeProperty And AnnotationProperty

Three local resources are declared as both `owl:DatatypeProperty` and `owl:AnnotationProperty`:

- `conx-dn:classificationCode` at `conx-dn.ttl:1379`
- `conx-dn:classificationTable` at `conx-dn.ttl:1385`
- `conx-dn:identifier` at `conx-dn.ttl:1956`

Impact:

This property-type overlap can push the ontology outside the intended OWL profile and can confuse reasoners, documentation tools and SHACL generation. It also blurs whether these values are metadata annotations or data model fields.

Recommendation:

Split the modelling intent:

- If these values describe ontology terms or controlled reference entries, keep them as annotation properties only.
- If they are delivery-note data fields, keep them as datatype properties only and use separate annotation properties for term metadata.

### P1 - T-Box And Controlled A-Box Reference Data Are Mixed In One Graph

The ontology contains 64 local `owl:NamedIndividual` resources in the same file as the class and property model.

Examples:

- Profile individuals: `conx-dn:StandardProfile`, `conx-dn:BulkProfile`, `conx-dn:ConcreteProfile`
- Item property type individuals: `conx-dn:AdditionLocation`, `conx-dn:BIMObject`, `conx-dn:StrengthClass`
- Uniclass-related individuals: `conx-dn:Uniclass_FI_10_90`, `conx-dn:Uniclass_Ro_30_40_54`

Impact:

This conflicts with the repository rule that T-Box, A-Box examples and reference data remain separated. It also makes release/versioning harder, because controlled values may have a different lifecycle than ontology classes and properties.

Recommendation:

Keep the current file as the source-of-truth for now, but plan a follow-up split:

- T-Box remains under `https://www.construct-x.org/ontology/delivery-note#`.
- Controlled delivery-note reference values move to a `/vocab/` graph, for example `https://www.construct-x.org/vocab/delivery-note-profile#StandardProfile` or a similarly approved pattern.
- Preserve old IRIs through deprecation/mapping if any have already been shared externally.

### P2 - `conx-dn:Street` Violates The Local Naming Convention And Appears Semantically Suspicious

`conx-dn:Street` is declared as an `owl:DatatypeProperty` at `conx-dn.ttl:1137`, but datatype properties should be `lowerCamelCase`.

The term also has suspicious labels/comments:

- German label: `Lageplan`
- English label: `loin:has vertical datum`
- Comment: `TBD`

Impact:

This looks like a copied or unfinished modelling fragment rather than a stable delivery-note property. It may be confused with the declared `conx-dn:streetName` at `conx-dn.ttl:2204` and the undeclared `conx-dn:street` used at `conx-dn.ttl:124`.

Recommendation:

Treat this as a migration decision, not an automatic rename. Likely options:

- Delete/deprecate `conx-dn:Street` if it is accidental.
- Replace `conx-dn:street` restrictions with `conx-dn:streetName` if that is the intended field.
- If a separate street field is needed, introduce `conx-dn:street` as a lowercase datatype property and deprecate `conx-dn:Street`.

### P2 - External Imports Are Declared Without Tested Versions

The ontology imports:

- `http://www.w3.org/2004/02/skos/core`
- `http://www.w3.org/2006/vcard/ns`
- `http://www.w3.org/ns/locn`
- `http://www.w3.org/ns/org`

`network/imports.lock.yaml` documents these as imported, but `tested_version` remains `null`.

Impact:

Builds and validation may remain reproducible locally because imports are not fetched by the current parser, but semantic review and publication are incomplete until the intended external ontology versions are fixed.

Recommendation:

For each imported ontology, document the exact tested retrieval URL/date/version or approved canonical reference. If no stable version is available, document that decision explicitly.

### P2 - Referenced External Vocabularies Are Not Imported

The ontology references terms from:

- schema.org
- FOAF
- Uniclass

These are documented as `referenced-not-imported`.

Impact:

This is acceptable if intentional, but consumers need to know whether these references are informational alignments or semantic dependencies.

Recommendation:

Decide per vocabulary:

- keep as reference-only,
- convert to explicit `owl:imports`, or
- move to optional alignment modules.

Uniclass in particular may be better handled as reference data or alignment rather than a hard ontology import.

### P3 - Minor Documentation And Label Quality Issues Remain

Several comments and labels contain typos or unfinished wording, for example:

- `conx-dn:inProfile` comment: `links a term to the 1LS profile(s` at `conx-dn.ttl:1968`
- `conx-dn:xsdPath` comment: `serialisationfrom` at `conx-dn.ttl:2324`
- German field text includes typos such as `Emfpangsstellennummer`, `Duchführung`, and `Standardindentifikation`.

Impact:

These do not break RDF parsing, but they reduce documentation quality and confidence for public review.

Recommendation:

Run a documentation cleanup pass after the structural modelling issues are resolved.

## 4. Positive Findings

- Turtle parsing succeeds.
- Construct-X public ontology IRI pattern is applied.
- Prefix `conx-dn` follows the required `conx-{module}` convention.
- Repository category `domain` is not part of the public ontology IRI.
- No old `https://www.construct-x.org/1lieferschein/1.0` IRIs remain in the project source files outside generated `dist/` artifacts.
- German labels are stored as valid UTF-8; display issues seen in PowerShell output are not file-encoding defects.
- No SHACL shapes or examples were invented during integration.

## 5. Recommended Next Steps

1. Resolve undeclared local terms by confirming intended names and adding declarations or migrating references.
2. Split annotation/data property roles for `classificationCode`, `classificationTable`, and `identifier`.
3. Decide how to separate controlled `owl:NamedIndividual` reference data from the T-Box.
4. Decide the fate of `conx-dn:Street`, `conx-dn:street`, and `conx-dn:streetName`.
5. Lock external ontology versions or document why they remain unresolved.
6. Only after these decisions, create SHACL shapes and examples from the cleaned vocabulary.

## 6. Verification Commands

Last known checks:

```bash
uv run python scripts/validate.py
uv run pytest
```

Both commands passed after the ontology was integrated.

## 7. Historical Example

The undeclared conx-dn:street used in an owl:onProperty restriction illustrates the historical declaration problem. These findings are not claims about the current Delivery T-Box.
