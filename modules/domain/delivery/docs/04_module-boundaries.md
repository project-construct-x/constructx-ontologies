# Delivery: Module Boundaries

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 8 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Domain Responsibility
Delivery, delivery-specific Items, Shipment and transport contexts, Locations, optional weighings and simple references. The new class meaning is not merely a renamed document. Transport texts belong to TransportStage; transportMeansType belongs to TransportMeans.

## 2. Construct-X Core Module Reuse
| Core module | Reused concepts |
| --- | --- |
| Agent / Organization / Person | Actors and explicitly named contact persons |
| Participation | Participant, role, context and shared navigation |
| Contact | ContactPoint and ContactMethod |
| Address | LocationAssignment, Address and address roles |
| Document | Documentary evidence, DocumentReference and DocumentDistribution |
| Identifier | adms:Identifier and skos:notation |
| VSO | Optional additional properties |

No Core file is modified for this domain contract. `issueDate`, `issueTime`, `standardIdentification`, `sourceDocumentType` and `hasIssuerParticipation` remain domain properties with the Core Document as their domain. They are not defined by the Core ontology.

## 3. Example: A Location Is Not an Address
A quarry is a Location; its postal address is an Address. A LocationAssignment links them and specifies an address role. The organization operating the quarry is not the same RDF node. The delivery location can therefore receive a new address without losing its identity.

## 4. Documentary Boundary
Delivery is disjoint with Core Document. DocumentReference connects the delivery to an optional delivery-note document. Historical document IRIs remain document IRIs; a new instance identifies the Delivery. No owl:equivalentClass relationship equates it with the former DeliveryNote.

A delivery location can also use a `LocationAssignment` with `hasGeoReference` alone, for example an access gate without a postal address. If both are available the assignment can reference both.

## 5. Tested Core Editions

The Delivery ontology imports the following immutable ontology editions. Its shape graph separately imports the listed shape editions; these version numbers need not be equal. Core files are unchanged.

| Module | Ontology version | Core shape version |
| --- | --- | --- |
| agent | 0.1.1 | none |
| person | 0.2.1 | 0.3.0 |
| organization | 0.2.1 | 0.5.0 |
| participation | 0.3.1 | 0.3.1 |
| contact | 0.3.1 | 0.5.0 |
| address | 0.3.1 | 0.3.1 |
| document | 0.2.1 | 0.3.0 |
| identifier | 0.1.1 | 0.1.1 |
| vso | 0.1.1 | 0.1.1 |
