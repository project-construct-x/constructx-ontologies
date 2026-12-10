# Delivery: Domain Decisions

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Approved Simplifications
Delivery type and status are free strings. Header fields are optional to avoid invented information. deliveryDate means actual delivery; the time window is planned. No industry profiles or automatic UBL derivation.

## 2. Quantities, Weighings and Orders
Delivered quantity belongs directly to Item as a QuantitativeValue. Its value is xsd:decimal and unit a typed QUDT IRI. Weighing is optional and repeatable, with text or structured weights. Net weight is not automatically delivered quantity.

Orders may be referenced solely by number. Different Items may reference different orders. An order-line number does not require an order number. General and accounting references are not promoted to assumed document types.

## 3. Example
A delivery Item references an order by number, has a separate order-line reference and carries a simple textual weighing.

```turtle
@prefix ex: <https://example.org/delivery-decisions/> .
@prefix del: <https://w3id.org/constructx/delivery#> .
@prefix adms: <http://www.w3.org/ns/adms#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
ex:delivery a del:Delivery ; del:hasItem ex:item .
ex:item a del:Item ; del:hasOrderReference ex:order ;
    del:hasOrderLineReference ex:orderLine ; del:hasWeighing ex:weighing .
ex:order a del:OrderReference ; adms:identifier ex:orderId .
ex:orderId a adms:Identifier ; skos:notation "004711" .
ex:orderLine a del:OrderLineReference ; del:orderLineNumber "020" .
ex:weighing a del:Weighing ; del:weighingNote "Wiegeangabe laut Beleg" .
```

## 4. Provenance and Open Boundaries
Excel paths remain original provenance, not executable transformation rules. Without evidenced meaning, AdditionalDocumentReference and Note are treated as general references or weighing text. Consignments remain separate. Advanced partial-quantity routing, cross-delivery consolidated shipments and product master data are outside the MVP.

hasHandoverEvent anchors the handover record on Shipment. Spreadsheet rows 353/354 describe HandoverEvent values, not the domain of the link. Their path through EstimatedDespatchPeriod does not prove a completed handover. Direct attachment to Consignment or TransportStage is not part of this contract.

timeZoneOffset belongs to Core Address: rows 51, 60, 96, 132, 167, 204, 241, 275, 388 and 424 refer to PostalAddress/TimezoneOffset. The raw value remains a string, not an interpreted IANA time zone or an automatic adjustment to delivery/weighing times. Its domain statement exists only in Delivery; Core remains unchanged.

## 5. Intentionally Open Properties
Exactly four omitted domain/range declarations are intentional and may remain as OntoLens warnings. Bilingual rdfs:comment annotations give the reasons directly on the properties and in the generated HTML reference.

| Property | Intentionally open | Domain rationale | Remaining validation |
| --- | --- | --- | --- |
| `hasReference` | Domain | General references on different resources, such as Participation, Item, Location or Weighing, without equating those contexts. | Reference target needs an identifier, text, target or document reference. |
| `hasReferenceTarget` | Range | Any referenced resource, including an unknown type; no requirement for Document or Agent. | Reference subject; IRI or blank-node target, not a literal. |
| `description` | Domain | Domain descriptions on different resources. | Non-empty xsd:string or rdf:langString. |
| `note` | Domain | Free text on documents, contact points or delivery locations, for example. | Non-empty xsd:string or rdf:langString. |

owl:Thing is not inserted merely to suppress a warning. Open means reusable, not unchecked. hasReferenceTarget remains an object property; it is not opened to arbitrary literals.

## 6. Domain and Validation
The other tightened relationships use the domains in the [Term Catalog](05_term-catalog.md). OWL describes type implications of property usage. Alternative classes form one domain using owl:unionOf; several separate rdfs:domain statements would require all those classes simultaneously.

SHACL independently checks existing typing with sh:or or sh:class, without domain inference repairing incorrect subjects. Subclasses remain allowed, particularly DeliveryLocation as Location. That domain refinement introduced no new required relationship or cardinality. Existing examples, including MWS and Baresel, retain their structure and source values as a result.

## 7. Transport Text in the MVP
transportMeansType belongs separately to TransportMeans: 0..1 non-empty xsd:string, such as LKW, Anhänger, Schiff or Bahn. These examples are not exhaustive. No vehicle subclasses, SKOS values or transport-mode derivations are introduced. Truck and trailer remain separate means with their own identifiers, not type statements on a stage. See the [concept example](03_concept-model.md#8-transport-means-type).

travelTime, distance, transportCycle, route and transportStatus belong directly to TransportStage. Each is 0..1 non-empty xsd:string, not a VSO assignment or QuantitativeValue. Cycle is not yet a separate tour; route is not a separate route geometry. Units and planned/actual qualifiers stay uninterpreted text. Transport status has no fixed list, history or automatic deliveryStatus/deliveryDate derivation. Omit unknown values. Core, quantities, weights and existing driver/means relationships remain unchanged.
