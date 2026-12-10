# Migration from Delivery Note 0.4.1 to 0.5.0

**Status:** Historical, supplementary and non-normative
**Version:** 0.5.0
**As of:** 6 October 2026; documentation reorganized 3 November 2026
**Scope:** Historical domain/delivery-note contract

This records the earlier migration, not Delivery 0.9.0. Current contract: [Conceptual Model](03_concept-model.md) and [Migration 0.9](14_migration-0.9.md). Legacy unit fields below describe that historical state, not current valid quantities.

## 1. Breaking Version
0.5.0 was not a drop-in replacement for 0.4.1 instance data. At that time, ontology IRI and namespace stayed stable while the version IRI changed. Old data was not rewritten automatically. The former T-Box remains traceable in Git history. Earlier reports are explicitly historical.

## 2. Principal Changes
| Previous | Then-current model |
| --- | --- |
| Party, Seller, Shipper, Buyer, Receiver as domain classes | Core Agent/Organization/Person with Participation and role value |
| Local person, contact and address classes | Corresponding Core concepts |
| Phone/email directly on Contact | ContactPoint with ContactMethod and contactChannel |
| DeliveryPartyAssignment proposal | Core Participation |
| DeliveryLine/DeliveryNoteLine and deliveryLineNumber | DeliveryNoteLine with lineNumber |
| quantity plus hasUnit | deliveredQuantity with QuantitativeValue |
| netWeight/grossWeight/tareWeight literals | Same-named object properties to QuantitativeValue |
| Direct buyerOrderNumber/sellerOrderNumber | OrderReference with ADMS Identifier |
| Document requirement for every reference | Reference, OrderReference, AccountingReference |
| Local DocumentReference and Attachment | Core DocumentReference and DocumentDistribution |
| ShipmentStage | TransportStage |
| Local ItemProperty/ItemPropertyType | Core VSO and a separate feature vocabulary |
| hasProfile/inProfile, Standard/Bulk/ConcreteProfile | Removed |
| Street, PostalAddress and other duplicate terms | Core Address and its properties |

Changing weights from datatype to object properties requires real data migration. No owl:equivalentProperty statement hides this structural change.

## 3. Procedure
1. Retain the source graph and create a separate target graph.
2. Assign actors, roles, locations and identifiers using evidenced meaning.
3. Preserve ambiguous values as Reference or weighingNote.
4. Structure quantities only with known units; invent none.
5. Validate against combined domain and Core shapes.

## 4. Historical Example
A net value of `"19200"` became a netWeight resource only when its unit was known, with schema:value 19200.0 and schema:unitText `"kg"` in the then-current model. Without a unit, weighing text was retained pending clarification. Current Delivery quantities instead require qudt:hasUnit; see [Validation Requirements](06_shacl-requirements.md).
