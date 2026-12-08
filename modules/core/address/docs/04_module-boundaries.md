# Module Boundaries of the Address Module

**Status:** Confirmed through domain review and implemented\
**Version:** 0.3.1\
**As of:** 8 December 2026\
**Scope:** `core/address`

## 1. Purpose

This document explains which statements fall within the responsibility of the Address module and when another core module is responsible.

## 2. Responsibilities

| Topic | Responsible Module |
| ----- | ------------------ |
| Street, postal code, locality, and country | `core/address` |
| Email, telephone, and postal contact channel | `core/contact` |
| Person and organization | `core/person`, `core/organization` |
| Department, attention line and c/o for a particular delivery | Delivery Instructions (not included in the Core distribution) (optional) |
| Surveyed point or other geometry | Geographic model chosen by the application, e.g. GeoSPARQL |
| Model origin, coordinate reference system and datums | [Georeferencing](../../georeferencing/docs/04_module-boundaries.md), independently of Address |
| Domain-specific identifier structure | `core/identifier` |

## 3. Dependencies

The Address module references SKOS, ADMS, and external address sources, but does not adopt their models in full. Address roles and territory lists are maintained as separate reference data.
## 4. Deliberate Exclusions

The module defines neither a contact point nor an organization nor its own coordinate system. In the [North Gate example](../../georeferencing/examples/north-gate.ttl), `hasGeoReference` points to the threshold, not to the model origin or the coordinate reference system.
## 5. Illustrative Example

> A postal contact method references a location assignment. This keeps email and telephone in the Contact module, while street and locality are maintained in the Address module.

```text
ContactMethod -> LocationAssignment -> Address
```
## 6. Integration Rule

Other modules use `hasLocationAssignment`; they do not duplicate local properties for street, locality, or address role.

