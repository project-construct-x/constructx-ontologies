# Delivery: Shape Reference

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Identity
Graph `https://w3id.org/constructx/shapes/delivery/core`, version 0.9.0, prefix `del-sh`.
[conx-del-core.shacl.ttl](../shapes/conx-del-core.shacl.ttl) belongs to this domain module. Here, "core" means the basic domain shape set, not a modification of Construct-X Core modules.

## 2. Central Shapes
| Shape | Contract |
| --- | --- |
| Delivery | Items present; not a Document; planned window complete and ordered |
| Item | Exactly one owning Delivery; at most one Shipment assignment |
| Shipment | Exactly one Delivery |
| transportsItem | Typed Item of the same Delivery |
| hasDeliveryId / hasDeliveryNumber | At most one complete ADMSIdentifierShape value |
| deliveryType / deliveryStatus | At most one non-empty xsd:string |
| deliveryDate | At most one xsd:date |
| deliveryWindowStart / deliveryWindowEnd | At most one xsd:dateTime each |
| travelTime / distance / transportCycle / route / transportStatus | TransportStage subject; each optional, at most one non-empty xsd:string |
| transportMeansType | TransportMeans subject; optional, at most one non-empty xsd:string; no fixed value list |
| Quantity | Decimal value and QUDT unit IRI; no legacy unit field |
| hasDeliveredQuantity / hasPackQuantity | Item subject; at most one schema:QuantitativeValue per property, with the Quantity contract |
| hasNetWeight / hasGrossWeight / hasTareWeight | Weighing subject; at most one schema:QuantitativeValue per property, with the Quantity contract |
| hasReferenceIssuer | Reference subject; at most one Agent IRI |
| hasReferenceTarget | Reference subject; optional resource targets (IRI or blank node), with deliberately open range |
| Weighing | Text or weight present |
| OrderLineReference | Exactly one string order-line number |
| RoleContext and has...Participation | Matching context, role and explicit back-reference |
| hasClientParticipation | Delivery subject; valid Core Participation with CommissioningPartyRole and context back to that Delivery; 0..n |
| DriverParticipation | Valid Core Participation with DriverRole, Core Person (not Organization) and TransportStage context |
| DriverRoleUsage | Checks every DriverRole use, including reverse-only assignments |
| hasDriverParticipation | TransportStage subject; DriverParticipation with context back to that stage; 0..n |
| hasAssignedTransportMeans | Valid DriverParticipation; TransportMeans linked by hasTransportMeans from its context stage; 0..n |

Reused classes and properties retain their local type and value checks. Document fields, particularly issueDate and issueTime, require Core Document as subject.

## 3. Example
Delivery hasItem Item is valid. Shipment hasItem Item is invalid; Shipment uses transportsItem. A common article identifier does not make two Items identical.

## 4. Core Imports and Limits
Core shape imports are pinned independently of ontology versions: Person and Document 0.3.0, Organization and Contact 0.5.0, Participation and Address 0.3.1, Identifier and VSO 0.1.1. See the [tested Core editions](04_module-boundaries.md#5-tested-core-editions). The domain shape set invents no unit conversion, receipt confirmation or status history. See [Validation Requirements](06_shacl-requirements.md).

## 5. Property Contexts
Each property shape targets subjects of its property. Alternatives require at least one matching class (sh:or); single classes use sh:class. A subclass relationship suffices; inferred domain typing is not required.

The seven quantity/reference property shapes use the has-prefixed names above for both their shape identifiers and target predicates. No shapes target the removed unprefixed Delivery IRIs. Migrate existing data explicitly using the [rename table](14_migration-0.9.md#8-relationship-iri-renames); passing SHACL validation alone does not establish that unknown legacy predicates have been migrated.

| Shape | Allowed subject class |
| --- | --- |
| hasAccountingReference | conx-part:Participation or conx-del:Location |
| hasContactPerson | conx-part:Participation or conx-del:Location |
| hasAssignedTransportMeans | conx-part:Participation with DriverRole and a valid driver context |
| hasDriverParticipation | conx-del:TransportStage |
| hasDeliveryLocation | conx-del:Delivery, conx-del:Shipment or conx-del:Consignment |
| hasDeliveryTerms | conx-del:Shipment or conx-del:Consignment |
| hasHandoverEvent | conx-del:Shipment |
| hasLocation | conx-part:Participation or conx-del:Shipment |
| hasOrderReference | conx-del:Delivery or conx-del:Item |
| hasTransportStage | conx-del:Shipment or conx-del:Consignment |
| hasWeighing | conx-del:Item, conx-del:Shipment or conx-del:Consignment |
| timeZoneOffset | conx-addr:Address |
| travelTime / distance / transportCycle / route / transportStatus | conx-del:TransportStage |
| transportMeansType | conx-del:TransportMeans |

Target checks also apply. These relationships remain optional without additional minimum counts. The four [intentional exceptions](11_domain-decisions.md#5-intentionally-open-properties) retain their node/value checks without the specifically omitted source or target class.

A driver without a known vehicle is valid. When assigning one, membership only in another stage is insufficient. Driver validation uses the unchanged Core Person contract, including name fields, and rejects Organization or merely generic Agent participants. PickupParty and Carrier are not restricted to persons by this rule.

The five stage texts are checked independently. IRIs, blank-node values, numeric/duration/language literals, empty text and multiple values are rejected. Omission is valid. Units and planned/actual meanings are not interpreted; `"003"` remains a valid cycle string with leading zeros. Quantity checks are unchanged. transportStatus has no fixed list and creates neither delivery status nor date; different stages may carry different statuses.

transportMeansType uses the same string contract exclusively on TransportMeans. TransportStage, Delivery or Participation alone are invalid owners. TransportMeans subclasses and blank-node subjects remain valid. LKW, Anhänger, Schiff and Bahn are examples, not a sh:in list. Different means in one stage may have different types; each means has at most one type value.
