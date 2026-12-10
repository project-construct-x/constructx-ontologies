# Delivery: Roles and Context

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Role Mapping
| Navigation | Role | Context |
| --- | --- | --- |
| hasSupplierParticipation | participation-role:SupplierRole | Delivery |
| hasClientParticipation | participation-role:CommissioningPartyRole | Delivery |
| hasSellerParticipation | delivery-role:SellerRole | Delivery |
| hasShipperParticipation | delivery-role:ShipperRole | Delivery |
| hasBuyerParticipation | delivery-role:BuyerRole | Delivery |
| hasReceiverParticipation | delivery-role:ReceiverRole | Delivery |
| hasManufacturerParticipation | delivery-role:ManufacturerRole | Item |
| hasCarrierParticipation | delivery-role:CarrierRole | Shipment, Consignment or TransportStage |
| hasPickupPartyParticipation | delivery-role:PickupPartyRole | Shipment, Consignment or TransportStage |
| hasDriverParticipation | delivery-role:DriverRole | TransportStage |
| hasIssuerParticipation | delivery-role:IssuerRole | Core Document |

The nine domain roles use `https://www.construct-x.org/vocab/delivery-role#`: eight sourced from the spreadsheet and the explicitly added DriverRole without a claimed source row. CommissioningPartyRole and SupplierRole remain unchanged in the general Participation vocabulary. There are eleven navigation properties. Client is not equated with Buyer; Supplier, Seller and Shipper remain distinct, as do Driver and PickupParty. One actor may have multiple separate participations.

## 2. Navigation and Additional Information
All role-specific navigation properties are subproperties of part:hasParticipation. Their target is a Participation, not directly an organization or person. That instance carries part:hasParticipant, part:hasRole and the matching part:hasContext back-reference. No attributes are attached to RDF predicates.

hasClientParticipation has domain del:Delivery and range part:Participation. It is optional and repeatable (0..n). SHACL requires participation-role:CommissioningPartyRole and an explicit context pointing to that same Delivery. General Core navigation may still use CommissioningPartyRole in other contexts; only this specialized link is restricted to deliveries. Buyer and Client may be the same actor but use separate participations with distinct roles.

The established hasClientParticipation IRI is retained. Here client specifically means the commissioning party (Auftraggeber), not any customer or buyer. The obsolete ClientRole vocabulary IRI is no longer used, and no new local role alias is introduced.

Role-specific ContactPoints and LocationAssignments belong to Participation. hasContactPerson points to a named Core Person; that person's own contact point remains on Person. Customer, debtor and creditor numbers can be AccountingReferences on the participation. State an identifier issuer only when evidenced.

## 3. Buyer Example
A company is the buyer of a delivery. The participation makes that role explicit while keeping the company separate.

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

## 4. Document Issuer
Issuer uses Core Document as context. It is not automatically Supplier or Shipper. A signature alone does not establish IssuerRole. The [all-role example](../examples/all-role-participations.ttl) makes this distinction explicit and includes the used vocabulary instances.

## 5. Client Example
An organization commissions a delivery. The example does not claim it is also Buyer or Receiver. The reused general-vocabulary role instance is listed explicitly.

```turtle
@prefix ex: <https://example.org/delivery-client/> .
@prefix del: <https://w3id.org/constructx/delivery#> .
@prefix part: <https://w3id.org/constructx/participation#> .
@prefix org: <https://w3id.org/constructx/organization#> .
@prefix part-role: <https://w3id.org/constructx/vocab/participation-role#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:delivery a del:Delivery ;
    del:hasItem ex:item ;
    del:hasClientParticipation ex:client .
ex:item a del:Item .
ex:client a part:Participation ;
    part:hasContext ex:delivery ;
    part:hasRole part-role:CommissioningPartyRole ;
    part:hasParticipant ex:company .
ex:company a org:Organization ; org:name "Beispielauftraggeber GmbH" .
part-role:CommissioningPartyRole a part:Role, skos:Concept .
```

## 6. Driver and Vehicle
hasDriverParticipation has domain del:TransportStage and range part:Participation. The driver is a Core Person, not an Organization. The participation uses delivery-role:DriverRole and that same stage as part:hasContext. Delivery shapes also check Person and stage context for reverse-only DriverRole use without the optional forward link.

hasAssignedTransportMeans has domain part:Participation and range del:TransportMeans. Delivery shapes restrict it to valid driver participations. Every assigned means must be linked by hasTransportMeans from that participation's stage. Both links are optional and repeatable; a driver without a known vehicle is valid. This asserts neither a permanent driver-vehicle relationship nor employment with the carrier.

```turtle
@prefix ex: <https://example.org/delivery-driver/> .
@prefix del: <https://w3id.org/constructx/delivery#> .
@prefix part: <https://w3id.org/constructx/participation#> .
@prefix person: <https://w3id.org/constructx/person#> .
@prefix role: <https://www.construct-x.org/vocab/delivery-role#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:stage a del:TransportStage ;
    del:hasTransportMeans ex:vehicle ;
    del:hasDriverParticipation ex:driver .
ex:driver a part:Participation ;
    part:hasContext ex:stage ;
    part:hasRole role:DriverRole ;
    part:hasParticipant ex:alex ;
    del:hasAssignedTransportMeans ex:vehicle .
ex:alex a person:Person ;
    person:givenName "Alex" ; person:fullName "Alex Fahrerbeispiel" .
ex:vehicle a del:TransportMeans .
role:DriverRole a part:Role, skos:Concept .
```

This example is synthetic. PickupPartyRole with hasPickupPartyParticipation remains the pickup role; CarrierRole with hasCarrierParticipation remains the carrier. A driver who also collects goods has a separate pickup participation. The same vehicle may have another driver in another stage. Unreadable real-example names are neither completed nor inferred from signatures.
