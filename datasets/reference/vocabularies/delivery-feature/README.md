<a id="zusätzliche-lieferscheinmerkmale"></a>

# Additional Delivery Note Properties

**Status:** Draft<br>
**Version:** 0.1.0<br>
**As of:** 6 October 2026<br>
**Scope:** delivery-feature

<a id="1-zweck"></a>

## 1. Purpose

54 optional property definitions from the sheet Catalogue 1LS PRO 1.0.
No profiles, product classes, or fixed product requirements.
The terms are SKOS values, separate from the Delivery Note T-Box.
Original descriptions remain source information, not additional validation rules.

<a id="2-beispiel"></a>

## 2. Example

An item can have compressive strength as a VSO property with its own state:
`conx-vso:hasPropertyReference del-feature:CompressiveStrength`.
Free text is allowed in the MVP; substantiated numbers and units can be structured.
Multiple addition operations are not automatically grouped by identical property names.
Their raw information is retained; an event model is a future extension.

<a id="3-herkunft"></a>

## 3. Provenance

The `dcterms:source` targets are resolved in the
[source registry](../../../../modules/domain/delivery/mappings/one-delivery-note-fields.ttl).
The [field mapping](../../../../modules/domain/delivery/mappings/one-delivery-note-fields.json)
contains all original cells, target terms, and MVP cardinalities.
