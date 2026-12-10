# Delivery: Concept Diagram

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Model Overview
```mermaid
flowchart TB
    D["Delivery"] -->|hasItem 1..n| I["Item<br/>delivery-specific contents"]
    D -->|hasShipment 0..n| S["Shipment"]
    S -->|transportsItem 0..n| I
    I -->|hasDeliveredQuantity 0..1| Q["QuantitativeValue"]
    Q -->|qudt:hasUnit 1| U["QUDT Unit"]
    D -->|hasBuyerParticipation 0..n| P["Participation"]
    P -->|hasParticipant 1| A["Organization / Person"]
    P -->|hasContext 1| D
    D -->|hasDocumentReference 0..n| R["DocumentReference"]
    R -->|referencesDocument| DOC["Document<br/>optional delivery note"]
```

## 2. Example and Reading Guide
A delivery contains a material Item. Its Shipment transports that Item. Buyer Participation and the optional delivery-note document are different relationships of the Delivery. In the reverse direction, the Item belongs to exactly one Delivery. Arrow labels identify RDF predicates; quantities and roles are statements about instances, not attributes of predicates.

## 3. Detailed Views
See the [Conceptual Model](03_concept-model.md) and [detailed diagrams](diagrams/delivery-concept-model.md) for logistics, contact/location assignments, client and driver participations, stage texts and transport means types.
