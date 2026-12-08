# Concept Diagram of the Address Module

**Status:** Implemented Documentation View\
**Version:** 0.3.1\
**As of:** 8 December 2026\
**Scope:** `core/address`

## 1. Core Model

```mermaid
flowchart LR
    Resource[Any resource] -->|hasLocationAssignment| Assignment[LocationAssignment]
    Assignment -->|hasAssignedAddress 0..1| Address[Address]
    Assignment -->|hasLocationRole 1..n| Role[LocationRole]
    Assignment -->|hasGeoReference 0..1| Position[External geographic reference]
    Address -->|hasCountry| Country
    Address -->|hasAdministrativeArea| AdministrativeArea
    AdministrativeArea -->|hasBroaderAdministrativeTerritory 0..1| AdministrativeTerritory
    Country -.->|subclass of| AdministrativeTerritory
    AdministrativeArea -.->|subclass of| AdministrativeTerritory
```

## 2. Illustrative Example

> Each assignment includes an address, a geolocation, or both. Two gates may share a street address and use separate assignments to identify their respective access points.

## 3. Further Details

In the [North Gate example](../../georeferencing/examples/north-gate.ttl), the assignment points to the surveyed threshold. A separate `hasGeoReferencing` on the model revision describes the model origin and coordinate system. See the [concept model](03_concept-model.md#north-gate-site-access-before-a-postal-address-exists).
