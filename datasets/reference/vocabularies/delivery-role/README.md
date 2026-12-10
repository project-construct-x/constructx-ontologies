<a id="construct-x-lieferungsrollen"></a>

# Construct-X Delivery Roles

**Status:** Implemented vocabulary draft

**Version:** 0.1.0

**As of:** 3 November 2026

**Scope:** `datasets/reference/vocabularies/delivery-role`

<a id="1-zweck"></a>

## 1. Purpose

This separate SKOS Concept Scheme extends the general Participation role
vocabulary with eight substantiated 1Lieferschein roles and the explicitly
approved additional DriverRole. Each role is a `conx-part:Role` and a
`skos:Concept`, not a class.

<a id="2-rollen-und-quellen"></a>

## 2. Roles and Sources

| Term | German | English | Excel rows |
| --- | --- | --- | --- |
| `del-role:SellerRole` | Verkäufer | Seller | 63 |
| `del-role:ShipperRole` | Versender | Shipper | 99 |
| `del-role:BuyerRole` | Käufer | Buyer | 135 |
| `del-role:ReceiverRole` | Empfänger | Recipient | 170 |
| `del-role:CarrierRole` | Transporteur | Carrier | 19, 244 |
| `del-role:PickupPartyRole` | Abholer | Pickup Party | 23, 247 |
| `del-role:DriverRole` | Fahrer | Driver | none; domain addition dated 2026-11-03 |
| `del-role:ManufacturerRole` | Hersteller | Manufacturer | 355 |
| `del-role:IssuerRole` | Erstellerpartei | Issuing Party | 391 |

Source of the eight existing roles: `1Lieferschein Information Fields 1.02.xlsx`,
sheet `Catalogue 1LS PRO 1.0`, columns A through E.
Original labels and paths are stored on the roles as `dcterms:source`
resources. A trailing space in A170 and the line break in E63 are retained
there. The role labels have been cleaned up.

DriverRole is an explicit model extension, not a role derived from an Excel row. Its provenance is documented as `skos:changeNote`; no Excel source is fabricated for `dcterms:source`.

The complete [definitions and mapping boundaries](../../../../modules/domain/delivery/docs/10_delivery-roles.md)
explain recipient/location, pickup party/vehicle, and issuer/signature.

<a id="3-beispiel"></a>

## 3. Example

> The same company is both the seller and the shipper of a delivery.
> Two Participations with the same agent and context are created for this purpose.

```turtle
@prefix conx-part: <https://w3id.org/constructx/participation#> .
@prefix del-role: <https://www.construct-x.org/vocab/delivery-role#> .
@prefix ex: <https://example.org/delivery-note/> .

ex:seller a conx-part:Participation ;
    conx-part:hasParticipant ex:company ;
    conx-part:hasRole del-role:SellerRole ;
    conx-part:hasContext ex:delivery .
```

This data excerpt also requires the Agent typing from the
[complete Core example](../../../../modules/domain/delivery/examples/core-integration.ttl).
Role values must be loaded alongside the data for SHACL validation.

<a id="4-abgrenzung"></a>

## 4. Boundaries

CommissioningPartyRole, ContractorRole, and SupplierRole remain in the general
Participation vocabulary. There is no automatic equivalence with BuyerRole,
SellerRole, or ShipperRole and no unsubstantiated SKOS mapping relationship.
`originator` is not documented as a separate role entry in the authoritative
catalog. A receiving location is a place; a vehicle designation is not an agent.
IssuerRole uses the separate Core Document as its context, not Delivery.
An issuer role does not confirm a digital signature.

DriverRole identifies the person driving within a TransportStage. The Delivery shapes require Core Person and this context. PickupPartyRole remains the pickup party, and CarrierRole the carrier. The same person can have multiple separate participations. The optional vehicle assignment belongs to the driver participation and is restricted to transport means of the same stage; it is not attached permanently to a person, vehicle, or freight company.

<a id="5-version-und-nutzung"></a>

## 5. Version and Usage

Stable IRI: `https://www.construct-x.org/vocab/delivery-role`; version: `https://www.construct-x.org/vocab/delivery-role/0.1.0`.
The file [delivery-role.ttl](delivery-role.ttl) is registered through
[dataset.yaml](dataset.yaml). No `owl:imports` are asserted.
The vocabulary remains at version 0.1.0 independently of the Delivery T-Box 0.9.0.
The nine roles are made accessible there through dedicated
`has…Participation` properties; their targets are participation instances,
not the role values or actors themselves.
The [role overview with a Turtle example](../../../../modules/domain/delivery/docs/10_delivery-roles.md)
describes these optional links and their context rules.
