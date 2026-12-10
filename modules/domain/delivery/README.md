# Delivery

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Summary
This domain module describes deliveries, their delivery-specific items, participants and shipments. It replaces the former Delivery Note module. A delivery is not a document; a delivery note may be referenced separately.

Namespace: `https://w3id.org/constructx/delivery#`; prefix: `conx-del`.
The package follows the existing [documentation standard](../../core/DOCUMENTATION.md).

The 8 December 2026 compatibility update aligns Core imports, vocabulary references and all 93 term labels. See the [migration notes](docs/14_migration-0.9.md#7-core-compatibility-and-naming-cleanup) and [tested Core editions](docs/04_module-boundaries.md#5-tested-core-editions). Core files and original example JSON remain unchanged.

The 10 December 2026 follow-up removes the seven remaining nominal property IRIs. Quantity and reference links now consistently use has-prefixed IRIs, with no legacy aliases or naming exceptions. Existing data and queries need the [explicit rename migration](docs/14_migration-0.9.md#8-relationship-iri-renames).

## 2. Accessible Example
A construction company receives 28.08 tonnes of recycled material. The delivery contains an Item with this quantity. A Shipment transports the Item. A buyer Participation identifies the company in that context. The delivery-note document records the transaction; it is not the transaction itself.

## 3. Model Scope
Delivery identity and number, literal delivery type and status, actual delivery date and a planned time window. Items carry quantities, order references and optional weighings. Locations, transport stages, drivers, typed transport means and additional VSO properties are supported. No DeliveryNote, DeliveryNoteLine or Receipt class, and no industry profiles.

## 4. Documentation
[Documentation index](docs/00_index.md), [Conceptual Model and Turtle](docs/03_concept-model.md), [Roles](docs/10_delivery-roles.md), [Migration 0.9](docs/14_migration-0.9.md), [HTML reference](docs/delivery.html).
Detailed documentation is in English. The [Confluence summary](docs/09_confluence-overview.md) retains German as the documented publication-language exception.

## 5. Technical Artifacts
[T-Box](ontology/conx-del.ttl), [SHACL](shapes/conx-del-core.shacl.ttl), [metadata](module.yaml), [MVP example](examples/delivery-mvp.ttl), [all roles](examples/all-role-participations.ttl), [MWS](<examples/LS MWS.ttl>), [Baresel](<examples/LS Baresel.ttl>).
