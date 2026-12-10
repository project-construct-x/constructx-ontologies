# Delivery: Validation Requirements

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Structure
- Delivery: at least one Item, and not a Document.
- Item: exactly one owning Delivery; at most one transporting Shipment.
- Shipment: exactly one Delivery; transportsItem only references that delivery's Items.
- Do not infer global product identity from an Item.
- Each of the seven header properties is optional, single-valued and correctly typed.
- A time window needs both boundaries or neither; start must not exceed end.

## 2. Retained Contracts
Quantities use exactly one decimal value and an IRI typed as qudt:Unit. schema:unitCode and schema:unitText are invalid on the five structured quantity relationships. Other VSO unit contracts are not changed.

A Weighing needs text or at least one weight. A Reference needs an identifier, text, target or document reference. An OrderLineReference needs a string line number; its order is optional. sourceLineNumber is optional and preserves leading zeros.

travelTime, distance, transportCycle, route and transportStatus are deliberately plain text on TransportStage: each 0..1 non-empty xsd:string, not a quantity or VSO state. Each property has a subject check without inference; TransportMeans, Participation, Consignment or Shipment alone are not valid owners. TransportStage subclasses remain valid. Numbers, duration literals, language-tagged strings, resources and multiple values are rejected. Units, leading zeros and planned/actual qualifiers remain uninterpreted text. transportStatus has no controlled values or history, stays separate from deliveryStatus and does not create a delivery date.

transportMeansType instead describes TransportMeans: 0..1 non-empty xsd:string. Values such as `"LKW"`, `"Anhänger"`, `"Schiff"` and `"Bahn"` are examples, not an exhaustive list. Subject typing is checked without inference. Numbers, language literals, resources, empty text and multiple values are rejected. A truck and trailer are separate instances, not multiple types on one means. Core, driver and stage contracts remain unchanged.

## 3. Participations
Role-specific navigation requires the matching role, a valid Core Participation and the same explicit context. Issuer refers to Document; Client and Buyer refer to Delivery. hasClientParticipation requires the existing participation-role:CommissioningPartyRole, not BuyerRole. It remains optional and repeatable. Client and Supplier remain usable in other Core contexts through general Core navigation.

DriverRole requires a valid Core Person, not Organization, and a TransportStage context. This applies even to reverse-only role assignments without hasDriverParticipation. The forward link has domain TransportStage and range Participation and must point back to that same stage. Driver and PickupParty are not equated or inferred from one another.

hasAssignedTransportMeans is optional and repeatable on valid driver participations. Its target is a TransportMeans explicitly linked by hasTransportMeans from the same context stage. Assigning a vehicle directly to Person, to a pickup/carrier participation, or only to another stage is invalid. Multiple drivers/vehicles, drivers without vehicles and separate driver/pickup participations of the same person are valid. Core contracts and general navigation are unchanged.

## 4. Example
A shipment of delivery A may not transport an Item of delivery B. Two separate quantities of the same material use two Item nodes; both may carry the same article identifier.

## 5. Test Execution
Tests load imports and reference data locally, with `do_owl_imports=False` and no network resolution. Positive and negative cases cover structure, references, quantities, roles, source values and datatypes. SHACL supplements OWL; it does not verify the truth of a free-text status.

## 6. Subject Contexts and Open Properties
The ten previously tightened domains are enforced through sh:targetSubjectsOf shapes. Alternatives are OR choices, including subclasses such as DeliveryLocation. The full mapping is in the [Shape Reference](07_core-shapes.md#5-property-contexts).

Validation uses `inference="none"`: inferred domains must not repair missing or incorrect subject types. Item hasTransportStage TransportStage is invalid; Shipment and Consignment are valid. timeZoneOffset belongs to Address, not Delivery or Weighing. Delivery terms directly on Delivery and handovers directly on Consignment remain outside the contract.

hasReference, description and note intentionally have no subject-class check. hasReferenceTarget intentionally has no target-class check. Their existing node, text and reference checks remain; see the [rationale](11_domain-decisions.md#5-intentionally-open-properties).

Regression tests cover allowed alternatives, subclasses, wrong or untyped subjects, invalid values and the four intentional exceptions. All seven Turtle examples remain validated against Delivery and the local Core shapes.
