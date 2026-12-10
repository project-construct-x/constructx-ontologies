# Delivery: Conceptual Model

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Fundamental Decision
`Delivery` is the actual domain delivery, explicitly not a `conx-doc:Document`. `Item` describes its particular contents, not a shared product master record. DeliveryNoteLine and hasLine are removed.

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

## 2. Header Fields
| Property | Meaning | Datatype / target | Cardinality |
| --- | --- | --- | --- |
| hasDeliveryId | Technical delivery ID | adms:Identifier | 0..1 |
| hasDeliveryNumber | Business delivery number | adms:Identifier | 0..1 |
| deliveryType | Delivery type as free text | xsd:string | 0..1 |
| deliveryStatus | Delivery status as free text | xsd:string | 0..1 |
| deliveryDate | Actual delivery date | xsd:date | 0..1 |
| deliveryWindowStart | Agreed/planned start | xsd:dateTime | 0..1 |
| deliveryWindowEnd | Agreed/planned end | xsd:dateTime | 0..1 |

Omit both time-window boundaries or supply both; start must not exceed end. Do not invent a missing time zone. Boundaries must be comparable. A free-text status does not imply an event date.

## 3. Items and Shipments
A delivery has at least one Item. Each Item belongs to exactly one delivery. Article identifiers may match, but Items of different deliveries remain different instances. Quantity, optional weighings, hasOrderReference and hasOrderLineReference belong directly to Item. sourceLineNumber is only an optional source number, not a separate line.

In the MVP, each Shipment belongs to exactly one delivery. transportsItem may reference only that delivery's Items. An Item belongs to at most one Shipment. Split quantities require separate Items with their own quantities; the relationship itself has no quantity attributes. TransportStage describes a shipment's transport sections. A Shipment without known Item assignments is allowed. Consignments remain separate transport contexts without implicit Item splitting.

## 4. Participants, Locations and Documents
Client, Buyer, Seller, Shipper, Receiver and Supplier refer to Delivery. Manufacturer refers to Item; Carrier and PickupParty to Shipment, Consignment or TransportStage. Driver refers only to TransportStage, and Issuer to Document. See [Roles](10_delivery-roles.md).

TransportStage has the readable English label Transport stage and the German label Transportstufe. hasDriverParticipation optionally links a separate DriverRole Participation with a Core Person participant and that stage as context. hasAssignedTransportMeans optionally assigns means linked to the same stage by hasTransportMeans. Multiple drivers and means are allowed. This asserts neither permanent employment with a carrier nor a permanent driver on a vehicle. Driver and pickup party remain distinct roles. See the [driver diagram](diagrams/delivery-concept-model.md#5-driver-in-transport-context).

hasClientParticipation optionally links Delivery to a Participation using the existing participation-role:CommissioningPartyRole, not directly to an actor. A client is not automatically a buyer. The same actor can have separate participations; context explicitly points back to the same delivery.

DeliveryLocation is the physical delivery location and a subclass of Location. An address describes it through Core LocationAssignment. A construction site is not automatically the recipient organization. Contact points may belong to a Participation, Location or explicitly named Person; ownership stays specific.

hasDeliveryLocation is allowed on Delivery, Shipment and Consignment. hasLocation links Participation or Shipment to a general Location, such as a plant. hasContactPerson and hasAccountingReference belong to Participation or Location, including DeliveryLocation. timeZoneOffset describes the separate Address, not a location or delivery event.

Shipment and Consignment can have delivery terms and transport stages. Both, as well as Item, can have optional weighings; their context is not automatically the weighed object. HandoverEvent is attached to Shipment. General references and free text remain reusable as documented in [Domain Decisions](11_domain-decisions.md#5-intentionally-open-properties).

A delivery note is optionally a Core Document with document-type:deliveryNote. Its number remains adms:identifier; issueDate and issueTime are document-related domain additions. Separate source values are preserved, even a time without a date. conx-doc:issued remains available for explicitly provided combined values. Do not automatically copy them to deliveryDate or hasDeliveryNumber.

## 5. Complete Synthetic Example
The header values below are deliberately invented and unambiguous. The example needs no delivery-note document. Original example literals are preserved.

```turtle
@prefix ex: <https://example.org/delivery-demo/> .
@prefix del: <https://w3id.org/constructx/delivery#> .
@prefix part: <https://w3id.org/constructx/participation#> .
@prefix org: <https://w3id.org/constructx/organization#> .
@prefix role: <https://www.construct-x.org/vocab/delivery-role#> .
@prefix adms: <http://www.w3.org/ns/adms#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix schema: <https://schema.org/> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:delivery a del:Delivery ;
    del:hasDeliveryId ex:id ; del:hasDeliveryNumber ex:number ;
    del:deliveryType "Anlieferung" ; del:deliveryStatus "erfolgt" ;
    del:deliveryDate "2026-10-27"^^xsd:date ;
    del:deliveryWindowStart "2026-10-27T10:00:00+01:00"^^xsd:dateTime ;
    del:deliveryWindowEnd "2026-10-27T12:00:00+01:00"^^xsd:dateTime ;
    del:hasItem ex:item ; del:hasShipment ex:shipment ;
    del:hasBuyerParticipation ex:buyer .
ex:id a adms:Identifier ; skos:notation "delivery-000001" .
ex:number a adms:Identifier ; skos:notation "L-000123" .
ex:item a del:Item ; del:itemName "RC-Material" ;
    del:hasDeliveredQuantity ex:quantity .
ex:quantity a schema:QuantitativeValue ;
    schema:value "28.08"^^xsd:decimal ; qudt:hasUnit unit:TONNE .
unit:TONNE a qudt:Unit .
ex:shipment a del:Shipment ; del:transportsItem ex:item .
ex:buyer a part:Participation ;
    part:hasContext ex:delivery ; part:hasRole role:BuyerRole ;
    part:hasParticipant ex:customer .
ex:customer a org:Organization ; org:name "Beispielbau GmbH" .
role:BuyerRole a part:Role, skos:Concept .
```

## 6. Limits
No state machine, status history, product catalog, receipt confirmation or cross-delivery shipment consolidation. Separate quantities have separate QuantitativeValues; net weight and delivered quantity remain different even when numerically equal. More advanced transport assignments require a future contract.

## 7. Transport Fields as Literals
Travel time, distance, cycle, route and transport status belong directly to TransportStage, not a vehicle or driver. All five are optional data properties with domain TransportStage, range xsd:string and cardinality 0..1. Values must not be empty. They use neither VSO nor QuantitativeValue.

| Property | German label | English label | Example value |
| --- | --- | --- | --- |
| travelTime | Fahrzeit | Travel time | ca. 45 min |
| distance | Distanz | Distance | 32 km |
| transportCycle | Umlauf | Transport cycle | Umlauf 003 |
| route | Route | Route | Werk - Baustelle über B1 |
| transportStatus | Transportstatus | Transport status | unterwegs |

```turtle
@prefix ex: <https://example.org/delivery-transport-text/> .
@prefix del: <https://w3id.org/constructx/delivery#> .

ex:consignment a del:Consignment ; del:hasTransportStage ex:stage .
ex:stage a del:TransportStage ;
    del:hasTransportMeans ex:truck ;
    del:travelTime "ca. 45 min" ;
    del:distance "32 km" ;
    del:transportCycle "Umlauf 003" ;
    del:route "Werk - Baustelle über B1" ;
    del:transportStatus "unterwegs" .
ex:truck a del:TransportMeans ; del:transportMeansType "LKW" .
```

This is synthetic data; literals without language tags are xsd:string. Units remain in the text, as do known planned/actual qualifiers, for example `"geplant: 18 km"`. There is no automatic conversion, calculation or planned/actual interpretation. Travel time is not automatically total duration including waiting. Cycle is a designation or description, not an asserted return journey, count or separate tour. Route is free text without geometry or ordered location nodes.

transportStatus describes only this stage's current status. `"geplant"`, `"unterwegs"` and `"abgeschlossen"` are examples, not an exhaustive list. No status history or transition rules are introduced. deliveryStatus remains separate on Delivery; completing a section neither completes the delivery automatically nor sets deliveryDate.

The [MVP example](../examples/delivery-mvp.ttl) contains a stage with all these fields and one without them. The [role example](../examples/all-role-participations.ttl) combines them with driver and vehicle assignments. See the [Mermaid detail](diagrams/delivery-concept-model.md#6-transport-fields-as-literals). Core, quantities and weighing contracts stay unchanged.

## 8. Transport Means Type
A transport stage uses a truck and trailer. They are separate means with their own type and optional identifier. Another stage may use a ship or rail vehicle. transportMeansType belongs directly to TransportMeans, not the stage or driver: domain TransportMeans, range xsd:string, optional and at most once (0..1), non-empty. Labels: Transportmittelart / Transport means type.

```turtle
@prefix ex: <https://example.org/delivery-means-types/> .
@prefix del: <https://w3id.org/constructx/delivery#> .

ex:consignment a del:Consignment ;
    del:hasTransportStage ex:roadStage, ex:waterStage, ex:railStage .
ex:roadStage a del:TransportStage ;
    del:hasTransportMeans ex:truck, ex:trailer .
ex:waterStage a del:TransportStage ; del:hasTransportMeans ex:ship .
ex:railStage a del:TransportStage ; del:hasTransportMeans ex:rail .
ex:truck a del:TransportMeans ; del:transportMeansType "LKW" .
ex:trailer a del:TransportMeans ; del:transportMeansType "Anhänger" .
ex:ship a del:TransportMeans ; del:transportMeansType "Schiff" .
ex:rail a del:TransportMeans ; del:transportMeansType "Bahn" .
```

This synthetic example does not assert stage order. The four names remain text values, not an exhaustive vocabulary, SKOS instances or new classes. `"Bahn"` retains the chosen wording without automatically becoming a train, wagon or separate transport mode. No VSO assignment or derivation of deliveryType is introduced. Unknown types may be omitted.

Registration plates remain separate Identifiers on each means. Driver assignments remain on Participation and may point to a particular means of that stage. The [role example](../examples/all-role-participations.ttl) gives truck and trailer separate identifiers and explicitly assigns the driver to the truck. See the [Mermaid detail](diagrams/delivery-concept-model.md#7-transport-means-type).
