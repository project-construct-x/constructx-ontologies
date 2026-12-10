# Delivery: Detailed Diagrams

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Contents and Logistics
```mermaid
flowchart TB
    D["Delivery"] -->|hasItem| I["Item"]
    D -->|hasShipment| S["Shipment"]
    S -->|transportsItem| I
    S -->|hasConsignment| C["Consignment"]
    S -->|hasTransportStage| T["TransportStage"]
    C -->|hasTransportStage| T
    T -->|hasTransportMeans| M["TransportMeans"]
    S -->|hasDeliveryTerms| TERMS["DeliveryTerms"]
    C -->|hasDeliveryTerms| TERMS
    S -->|hasHandoverEvent| H["HandoverEvent"]
    I -->|hasDeliveredQuantity| Q["QuantitativeValue"]
    I -->|hasWeighing| W["Weighing"]
    S -->|hasWeighing| W
    C -->|hasWeighing| W
    W -->|hasNetWeight / hasGrossWeight / hasTareWeight| QW["separate QuantitativeValue"]
    I -->|hasOrderLineReference| OL["OrderLineReference"]
    OL -->|referencesOrder optional| O["OrderReference"]
    D -->|hasOrderReference| O
    I -->|hasOrderReference| O
```

## 2. Roles, Contacts and Addresses
```mermaid
flowchart TB
    D["Delivery"] -->|hasBuyerParticipation| P["Participation"]
    P -->|hasContext| D
    P -->|hasRole| R["BuyerRole"]
    P -->|hasParticipant| A["Organization"]
    P -->|hasAccountingReference| N["AccountingReference"]
    P -->|hasContactPerson| PERSON["Person"]
    PERSON -->|hasContactPoint| PC["personal ContactPoint"]
    P -->|hasContactPoint| CP["role-specific ContactPoint"]
    P -->|hasLocationAssignment| AA["LocationAssignment"]
    AA -->|hasAssignedAddress| ADDRESS["Address"]
    D -->|hasDeliveryLocation| L["DeliveryLocation"]
    L -->|hasLocationAssignment| LA["separate LocationAssignment"]
    LA -->|hasAssignedAddress| AD["delivery address"]
```

Organization, Person, Participation, Location and Address are separate instances. Equal names or identifiers do not establish identity.

This view shows one valid context, not an exclusive domain. hasDeliveryLocation is also allowed on Shipment or Consignment. hasContactPerson and hasAccountingReference are also allowed on Location, including DeliveryLocation. hasLocation links Participation or Shipment to Location. The original timeZoneOffset belongs only to Address. Shared target boxes in the logistics view show allowed relationships, not a requirement to reuse the same instance.

## 3. Example with a Document
```mermaid
flowchart TB
    D["Delivery<br/>delivery number, delivery date"] -->|hasDocumentReference| REF["DocumentReference"]
    REF -->|referencesDocument| DOC["Core Document<br/>document number, issueDate, issueTime"]
    DOC -->|hasDocumentType| TYPE["deliveryNote"]
    DOC -->|hasIssuerParticipation| ISSUER["Participation / IssuerRole"]
    DOC -->|hasDistribution| FILE["Distribution / attachment"]
```

The former DeliveryNote class no longer exists. The document-type:deliveryNote vocabulary instance remains unchanged. No relationship goes through a DeliveryLine node.

## 4. Client Participation
```mermaid
flowchart LR
    D["Delivery"] -->|hasClientParticipation 0..n| P["Participation"]
    P -->|hasContext 1| D
    P -->|hasRole 1| R["participation-role:CommissioningPartyRole<br/>client"]
    P -->|hasParticipant 1| A["Agent<br/>organization or person"]
```

Domain is Delivery and range is Participation. CommissioningPartyRole belongs to the general role vocabulary. The participation does not point to a Buyer; the same actor may have distinct client and buyer participations.

## 5. Driver in Transport Context
```mermaid
flowchart TB
    T["TransportStage<br/>transport stage"] -->|hasDriverParticipation 0..n| P["Participation<br/>driver participation"]
    P -->|hasContext 1| T
    P -->|hasRole 1| R["delivery-role:DriverRole<br/>driver"]
    P -->|hasParticipant 1| A["Core Person"]
    T -->|hasTransportMeans 0..n| M["TransportMeans<br/>transport means"]
    P -->|hasAssignedTransportMeans 0..n| M
```

Assigning means to the driver participation is optional. If supplied, each means must belong to that participation's context stage. No permanent assignment to Person or vehicle and no automatic relationship to a carrier company is asserted. PickupPartyRole remains a separate participation even when the same person performs both tasks.

## 6. Transport Fields as Literals
```mermaid
flowchart LR
    T["TransportStage"] -->|travelTime 0..1| TIME["ca. 45 min<br/>xsd:string"]
    T -->|distance 0..1| DIST["32 km<br/>xsd:string"]
    T -->|transportCycle 0..1| CYCLE["Umlauf 003<br/>xsd:string"]
    T -->|route 0..1| ROUTE["Werk - Baustelle über B1<br/>xsd:string"]
    T -->|transportStatus 0..1| STATUS["unterwegs<br/>xsd:string"]
```

The five right-hand boxes contain literal values, not separate instances or classes. They are optional text and create no quantity resources, route objects or tours. Units and planned/actual qualifiers are not interpreted automatically. transportStatus applies only to the stage; deliveryStatus remains on Delivery. Original example strings retain their language. See the [Turtle example](../03_concept-model.md#7-transport-fields-as-literals).

## 7. Transport Means Type
```mermaid
flowchart LR
    T["TransportStage"] -->|hasTransportMeans| TRUCK["TransportMeans<br/>truck instance"]
    T -->|hasTransportMeans| TRAILER["TransportMeans<br/>trailer instance"]
    TRUCK -->|transportMeansType 0..1| TT["LKW<br/>xsd:string"]
    TRAILER -->|transportMeansType 0..1| AT["Anhänger<br/>xsd:string"]
```

The type is a literal on each means. Ship and rail means follow the same pattern; no new classes or type statement on TransportStage are introduced. Identifiers and optional driver assignments continue to identify concrete instances. See the [four-type Turtle example](../03_concept-model.md#8-transport-means-type).
