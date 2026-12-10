# Delivery Note Integration Analysis

**Status:** Historical, supplementary and non-normative
**Version:** 0.4.1
**As of:** Original 0.4.1 record; documentation reorganized 3 November 2026
**Scope:** Historical domain/delivery-note integration

This preserves the findings and references of the original 0.4.1 analysis. They are not the current Delivery 0.9.0 contract. Current references: [Conceptual Model](03_concept-model.md), [Source Analysis](01_source-analysis.md) and [Migration 0.9](14_migration-0.9.md).

Source file: `D:/TopBraidWorkspace/LieferscheinOntologie/LieferscheinV2.ttl`

Repository file: `modules/domain/delivery-note/ontology/conx-dn.ttl`

## 1. Parsed Metadata

- Triple count: 1768
- Ontology IRI: `https://www.construct-x.org/ontology/delivery-note`
- Version IRI: `https://www.construct-x.org/ontology/delivery-note/0.4.1`
- Version info: `0.4.1`
- Preferred namespace prefix: `conx-dn`
- Preferred namespace URI: `https://www.construct-x.org/ontology/delivery-note#`
- Created: `2026-07-04`
- Modified: `2026-07-13`
- License: `https://creativecommons.org/licenses/by/4.0/`
- Publisher: `Construct-X Konsortium`
- Source: `Catalogue 1LS PRO 1.0, Information Fields v1.02`

## 2. Namespace Alignment

Previous identifiers in the source ontology:

- Ontology IRI: `https://www.construct-x.org/1lieferschein/1.0`
- Namespace: `https://www.construct-x.org/1lieferschein/1.0#`
- Version IRI: `https://www.construct-x.org/1lieferschein/1.0/0.4.1`
- Prefix: `conx`

Applied Construct-X convention:

- Ontology IRI: `https://www.construct-x.org/ontology/delivery-note`
- Namespace: `https://www.construct-x.org/ontology/delivery-note#`
- Version IRI: `https://www.construct-x.org/ontology/delivery-note/0.4.1`
- Prefix: `conx-dn`

The repository category `domain` is intentionally not part of the public ontology IRI.

## 3. Imports And External References

Declared `owl:imports`:

- `http://www.w3.org/2004/02/skos/core`
- `http://www.w3.org/2006/vcard/ns`
- `http://www.w3.org/ns/locn`
- `http://www.w3.org/ns/org`

Referenced but not imported:

- `https://schema.org/`
- `http://xmlns.com/foaf/0.1/`
- `https://uniclass.thenbs.com/taxon/`

Tested external versions are not known and remain `null` in `network/imports.lock.yaml`.

## 4. T-Box And A-Box Assessment

T-Box content found:

- OWL ontology header
- 36 named OWL classes
- 40 OWL object properties
- 69 OWL datatype properties
- 5 Construct-X annotation properties
- subclass, domain, range, restriction and property axioms

A-Box / controlled reference data found:

- 64 `owl:NamedIndividual` resources
- Profile individuals such as `conx-dn:StandardProfile`, `conx-dn:BulkProfile`, `conx-dn:ConcreteProfile`
- Item-property-type individuals such as `conx-dn:AdditionLocation`, `conx-dn:BIMObject`, `conx-dn:StrengthClass`
- Uniclass-related reference individuals and links

These appear to be controlled reference data rather than operative delivery-note instances. For strict separation, they should be reviewed for later extraction into a `/vocab/` graph.

## 5. Convention Findings

- Construct-X ontology IRI, version IRI, namespace and prefix were aligned.
- Repository path was aligned to `modules/domain/delivery-note`.
- Local class names follow `UpperCamelCase`.
- Object properties follow `lowerCamelCase`; `classifiedAs` should be reviewed as an accepted relation verb.
- DataProperty `conx-dn:Street` starts with an uppercase letter and should be reviewed before any public release.
- No SHACL shapes were generated.
- No domain classes, properties or axioms were renamed beyond namespace and prefix alignment.

## 6. Follow-Up

Before continuing with shapes or examples:

1. Decide whether `conx-dn:Street` should be migrated to `conx-dn:street` or deprecated in favor of an existing property.
2. Decide whether the 64 controlled NamedIndividuals should be moved to `https://www.construct-x.org/vocab/delivery-note...` resources.
3. Confirm external import versions for SKOS, vCard, LOCN and ORG.
4. Decide whether schema.org, FOAF and Uniclass should remain referenced-only or receive explicit dependency documentation.

## 7. Historical Example

The source ontology used https://www.construct-x.org/1lieferschein/1.0; the integration aligned it to the then-current delivery-note ontology IRI. This historical alignment is distinct from the later semantic migration to Delivery.
