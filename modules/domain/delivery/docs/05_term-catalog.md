# Delivery: Term Catalog

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 10 December 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Reading Guide
Namespace `https://w3id.org/constructx/delivery#`, prefix `conx-del`. Tables reflect the current T-Box. Domain alternatives mean OR (`owl:unionOf`), not simultaneous class requirements. An open domain is not unrestricted domain usage; shape contracts and documented contexts still apply. Cardinalities are in the [Shape Reference](07_core-shapes.md). Domain and range do not apply to class declarations; the four intentional property exceptions are justified in [Domain Decisions](11_domain-decisions.md#5-intentionally-open-properties).

The tables show the existing German and English ontology labels side by side for classes, object properties and data properties. Both language versions retain their exact spelling and capitalization from the T-Box.

## 2. Classes
| Term | German label | English label | Domain | Range |
| --- | --- | --- | --- | --- |
| `conx-del:AccountingReference` | Kontierungsbezug | Accounting reference | N/A | N/A |
| `conx-del:Consignment` | Transportauftrag | Consignment | N/A | N/A |
| `conx-del:Delivery` | Lieferung | Delivery | N/A | N/A |
| `conx-del:DeliveryLocation` | Lieferort | Delivery location | N/A | N/A |
| `conx-del:DeliveryTerms` | Lieferbedingungen | Delivery terms | N/A | N/A |
| `conx-del:HandoverEvent` | Übergabeereignis | Handover event | N/A | N/A |
| `conx-del:Item` | Artikel | Item | N/A | N/A |
| `conx-del:Location` | Standort | Location | N/A | N/A |
| `conx-del:OrderLineReference` | Bestellpositionsbezug | Order line reference | N/A | N/A |
| `conx-del:OrderReference` | Auftragsbezug | Order reference | N/A | N/A |
| `conx-del:Reference` | Referenz | Reference | N/A | N/A |
| `conx-del:Shipment` | Sendung | Shipment | N/A | N/A |
| `conx-del:TransportMeans` | Transportmittel | Transport means | N/A | N/A |
| `conx-del:TransportStage` | Transportstufe | Transport stage | N/A | N/A |
| `conx-del:Weighing` | Wiegung | Weighing | N/A | N/A |

TransportStage has the readable English label Transport stage; the former label ShipmentStage is not used. Its German label remains Transportstufe. DeliveryLocation is labeled Delivery location / Lieferort, DeliveryTerms is Delivery terms / Lieferbedingungen, and HandoverEvent is Handover event / Übergabeereignis.

## 3. Object Properties
| Term | German label | English label | Domain | Range |
| --- | --- | --- | --- | --- |
| `conx-del:hasDeliveredQuantity` | hat gelieferte Menge | has delivered quantity | conx-del:Item | schema:QuantitativeValue |
| `conx-del:hasGrossWeight` | hat Bruttogewicht | has gross weight | conx-del:Weighing | schema:QuantitativeValue |
| `conx-del:hasAccountingReference` | hat Kontierungsbezug | has accounting reference | conx-part:Participation / conx-del:Location | conx-del:AccountingReference |
| `conx-del:hasAssignedTransportMeans` | hat zugeordnetes Transportmittel | has assigned transport means | conx-part:Participation | conx-del:TransportMeans |
| `conx-del:hasBuyerParticipation` | hat Beteiligung als Käufer | has buyer participation | conx-del:Delivery | conx-part:Participation |
| `conx-del:hasCarrierParticipation` | hat Beteiligung als Transporteur | has carrier participation | conx-del:Shipment / conx-del:Consignment / conx-del:TransportStage | conx-part:Participation |
| `conx-del:hasClientParticipation` | hat Beteiligung als Auftraggeber | has client participation | conx-del:Delivery | conx-part:Participation |
| `conx-del:hasConsignment` | hat Transportauftrag | has consignment | conx-del:Shipment | conx-del:Consignment |
| `conx-del:hasContactPerson` | hat Kontaktperson | has contact person | conx-part:Participation / conx-del:Location | conx-person:Person |
| `conx-del:hasDeliveryId` | hat Lieferungs-ID | has delivery ID | conx-del:Delivery | adms:Identifier |
| `conx-del:hasDeliveryLocation` | hat Lieferort | has delivery location | conx-del:Delivery / conx-del:Shipment / conx-del:Consignment | conx-del:DeliveryLocation |
| `conx-del:hasDeliveryNumber` | hat Liefernummer | has delivery number | conx-del:Delivery | adms:Identifier |
| `conx-del:hasDeliveryTerms` | hat Lieferbedingungen | has delivery terms | conx-del:Shipment / conx-del:Consignment | conx-del:DeliveryTerms |
| `conx-del:hasDriverParticipation` | hat Beteiligung als Fahrer | has driver participation | conx-del:TransportStage | conx-part:Participation |
| `conx-del:hasHandoverEvent` | hat Übergabeereignis | has handover event | conx-del:Shipment | conx-del:HandoverEvent |
| `conx-del:hasIssuerParticipation` | hat Beteiligung als Erstellerpartei | has issuer participation | conx-doc:Document | conx-part:Participation |
| `conx-del:hasItem` | hat Artikel | has item | conx-del:Delivery | conx-del:Item |
| `conx-del:hasLocation` | hat Standort | has location | conx-part:Participation / conx-del:Shipment | conx-del:Location |
| `conx-del:hasManufacturerParticipation` | hat Beteiligung als Hersteller | has manufacturer participation | conx-del:Item | conx-part:Participation |
| `conx-del:hasOrderLineReference` | hat Bestellpositionsbezug | has order line reference | conx-del:Item | conx-del:OrderLineReference |
| `conx-del:hasOrderReference` | hat Auftragsbezug | has order reference | conx-del:Delivery / conx-del:Item | conx-del:OrderReference |
| `conx-del:hasPickupPartyParticipation` | hat Beteiligung als Abholer | has pickup party participation | conx-del:Shipment / conx-del:Consignment / conx-del:TransportStage | conx-part:Participation |
| `conx-del:hasReceiverParticipation` | hat Beteiligung als Empfänger | has receiver participation | conx-del:Delivery | conx-part:Participation |
| `conx-del:hasReference` | hat Referenz | has reference | open | conx-del:Reference |
| `conx-del:hasRelatedItem` | hat zugehörigen Artikel | has related item | conx-del:Item | conx-del:Item |
| `conx-del:hasSellerParticipation` | hat Beteiligung als Verkäufer | has seller participation | conx-del:Delivery | conx-part:Participation |
| `conx-del:hasShipment` | hat Sendung | has shipment | conx-del:Delivery | conx-del:Shipment |
| `conx-del:hasShipperParticipation` | hat Beteiligung als Versender | has shipper participation | conx-del:Delivery | conx-part:Participation |
| `conx-del:hasSupplierParticipation` | hat Beteiligung als Lieferant | has supplier participation | conx-del:Delivery | conx-part:Participation |
| `conx-del:hasTransportMeans` | hat Transportmittel | has transport means | conx-del:TransportStage | conx-del:TransportMeans |
| `conx-del:hasTransportStage` | hat Transportstufe | has transport stage | conx-del:Shipment / conx-del:Consignment | conx-del:TransportStage |
| `conx-del:hasWeighing` | hat Wiegung | has weighing | conx-del:Item / conx-del:Shipment / conx-del:Consignment | conx-del:Weighing |
| `conx-del:hasNetWeight` | hat Nettogewicht | has net weight | conx-del:Weighing | schema:QuantitativeValue |
| `conx-del:hasPackQuantity` | hat Verpackungsmenge | has pack quantity | conx-del:Item | schema:QuantitativeValue |
| `conx-del:hasReferenceIssuer` | hat Referenzvergeber | has reference issuer | conx-del:Reference | conx-agent:Agent |
| `conx-del:hasReferenceTarget` | hat Referenzziel | has reference target | conx-del:Reference | open |
| `conx-del:referencesOrder` | referenziert Auftrag | references order | conx-del:OrderLineReference | conx-del:OrderReference |
| `conx-del:hasTareWeight` | hat Taragewicht | has tare weight | conx-del:Weighing | schema:QuantitativeValue |
| `conx-del:transportsItem` | transportiert Artikel | transports item | conx-del:Shipment | conx-del:Item |

## 4. Data Properties
| Term | German label | English label | Domain | Range |
| --- | --- | --- | --- | --- |
| `conx-del:brandName` | Markenname | brand name | conx-del:Item | xsd:string / rdf:langString |
| `conx-del:deliveryDate` | Lieferdatum | delivery date | conx-del:Delivery | xsd:date |
| `conx-del:deliveryStatus` | Lieferstatus | delivery status | conx-del:Delivery | xsd:string |
| `conx-del:deliveryType` | Lieferart | delivery type | conx-del:Delivery | xsd:string |
| `conx-del:deliveryWindowEnd` | Ende Lieferzeitfenster | delivery window end | conx-del:Delivery | xsd:dateTime |
| `conx-del:deliveryWindowStart` | Beginn Lieferzeitfenster | delivery window start | conx-del:Delivery | xsd:dateTime |
| `conx-del:description` | Beschreibung | description | open | xsd:string / rdf:langString |
| `conx-del:determinationMethod` | Feststellungsmethode | determination method | conx-del:Weighing | xsd:string / rdf:langString |
| `conx-del:distance` | Distanz | distance | conx-del:TransportStage | xsd:string |
| `conx-del:handoverDate` | Übergabedatum | handover date | conx-del:HandoverEvent | xsd:date |
| `conx-del:handoverStatus` | Übergabestatus | handover status | conx-del:HandoverEvent | xsd:string |
| `conx-del:handoverTime` | Übergabeuhrzeit | handover time | conx-del:HandoverEvent | xsd:time |
| `conx-del:issueDate` | Ausstellungsdatum | issue date | conx-doc:Document | xsd:date |
| `conx-del:issueTime` | Ausstellungsuhrzeit | issue time | conx-doc:Document | xsd:time |
| `conx-del:itemName` | Artikelbezeichnung | item name | conx-del:Item | xsd:string / rdf:langString |
| `conx-del:locationName` | Standortbezeichnung | location name | conx-del:Location | xsd:string / rdf:langString |
| `conx-del:modelName` | Modellname | model name | conx-del:Item | xsd:string / rdf:langString |
| `conx-del:note` | Bemerkung | note | open | xsd:string / rdf:langString |
| `conx-del:orderLineNumber` | Bestellpositionsnummer | order line number | conx-del:OrderLineReference | xsd:string |
| `conx-del:personJobTitle` | Berufsbezeichnung der Person | person job title | conx-person:Person | xsd:string / rdf:langString |
| `conx-del:personTitle` | Personentitel | person title | conx-person:Person | xsd:string / rdf:langString |
| `conx-del:referenceKind` | Referenzart | reference kind | conx-del:Reference | xsd:string |
| `conx-del:referenceText` | Referenztext | reference text | conx-del:Reference | xsd:string / rdf:langString |
| `conx-del:route` | Route | route | conx-del:TransportStage | xsd:string |
| `conx-del:scaleNumber` | Waagennummer | scale number | conx-del:Weighing | xsd:string |
| `conx-del:sourceDocumentType` | Quelldokumenttyp | source document type | conx-doc:Document | xsd:string |
| `conx-del:sourceLineNumber` | Quellpositionsnummer | source line number | conx-del:Item | xsd:string |
| `conx-del:standardIdentification` | Standardidentifikation | standard identification | conx-doc:Document | xsd:string |
| `conx-del:termsCode` | Konditionscode | terms code | conx-del:DeliveryTerms | xsd:string |
| `conx-del:termsText` | Lieferbedingungstext | terms text | conx-del:DeliveryTerms | xsd:string / rdf:langString |
| `conx-del:timeZoneOffset` | Zeitzonenversatz | time zone offset | conx-addr:Address | xsd:string |
| `conx-del:transportCycle` | Umlauf | transport cycle | conx-del:TransportStage | xsd:string |
| `conx-del:transportMeansType` | Transportmittelart | transport means type | conx-del:TransportMeans | xsd:string |
| `conx-del:transportStatus` | Transportstatus | transport status | conx-del:TransportStage | xsd:string |
| `conx-del:travelTime` | Fahrzeit | travel time | conx-del:TransportStage | xsd:string |
| `conx-del:weighingDate` | Wiegedatum | weighing date | conx-del:Weighing | xsd:date |
| `conx-del:weighingNote` | Wiegeangabe | weighing note | conx-del:Weighing | xsd:string / rdf:langString |
| `conx-del:weighingObject` | Wiegegegenstand | weighing object | conx-del:Weighing | xsd:string / rdf:langString |
| `conx-del:weighingTime` | Wiegeuhrzeit | weighing time | conx-del:Weighing | xsd:time |

## 5. Examples
transportMeansType (Transport means type) belongs to each TransportMeans: 0..1 non-empty xsd:string, for example `"LKW"` (truck), `"Anhänger"` (trailer), `"Schiff"` (ship) or `"Bahn"` (rail). It is free text without fixed values or new vehicle classes. A truck and trailer are separate instances, not two type values on one node. See the [four-type example](03_concept-model.md#8-transport-means-type).

travelTime (Travel time), distance (Distance), transportCycle (Transport cycle), route (Route) and transportStatus (Transport status) each allow 0..1 non-empty xsd:string on TransportStage. The original example strings are `"ca. 45 min"` (approximately 45 minutes), `"32 km"`, `"Umlauf 003"` (transport cycle 003), `"Werk - Baustelle über B1"` (plant to construction site via road B1) and `"unterwegs"` (in transit). They introduce no VSO assignment, quantity resource, separate tour or route. transportStatus is not deliveryStatus and has no fixed value list or automatic derivation. See the [Turtle example](03_concept-model.md#7-transport-fields-as-literals).

Delivery hasItem Item, Item hasDeliveredQuantity QuantitativeValue and Shipment transportsItem Item are different relationships. An Item is delivery-specific; matching article numbers do not create a shared instance.

TransportStage hasDriverParticipation Participation identifies a driver in context. Participation hasAssignedTransportMeans TransportMeans optionally assigns a means of that stage; the Person is linked by part:hasParticipant. Delivery shapes require DriverRole, Core Person and the same TransportStage context. Both links are optional and repeatable. See [driver usage](10_delivery-roles.md#6-driver-and-vehicle).

## 6. Reuse and Removed Terms
The relationship verbs transportsItem and referencesOrder follow the current [naming conventions](../../../../docs/development/naming-conventions.md). Relationships need not always start with has or is. transportsItem describes transport, not Item ownership; ownership is expressed only by hasItem.

Construct-X Core modules provide actors, Participation, contacts, addresses, documents, identifiers and VSO. DeliveryNote, DeliveryNoteLine, hasLine and hasDeliveryNoteNumber are not part of this T-Box. sourceLineNumber retains only an optional source number. New headers and approved additions do not receive invented spreadsheet annotations. See [provenance](12_field-mapping.md).

## 7. Consistent Labels and Comments
Object-property labels are readable relationship phrases, not CamelCase copies or bare class/field names. hasContactPerson uses `has contact person`@en and `hat Kontaktperson`@de. hasDeliveryId uses `has delivery ID`@en, retaining uppercase ID. Property-shape names match the ontology labels. OntoLens generates the HTML reference from these annotations.

All 39 object-property IRIs are relationship phrases, with no legacy naming exceptions. The quantity and reference relationships use hasDeliveredQuantity, hasPackQuantity, hasNetWeight, hasGrossWeight, hasTareWeight, hasReferenceIssuer and hasReferenceTarget. Their English labels follow these IRIs directly, for example has net weight / hat Nettogewicht. The former unprefixed IRIs are removed, not retained as aliases; see the [migration table](14_migration-0.9.md#8-relationship-iri-renames). Original 1Lieferschein field names remain on source rows rather than becoming competing main relationship labels.

Comments explain source node, target and limits: quantities point to QuantitativeValue, identifiers to ADMS nodes, role links to Participation and order links to reference nodes. A contact person is not a contact point, a delivery location is not an address, and HandoverEvent does not automatically prove a completed handover. The editorial label cleanup itself changed no domains, ranges or validation rules.

All 93 named Delivery terms are checked: class labels use readable sentence case, property labels use lowercase English phrases derived from the local IRI, and German labels express the same meaning. The 10 December 2026 relationship-IRI rename is a breaking change for existing data and queries, but changes no domains, ranges, cardinalities or quantity units.

For example, handoverTime is handover time / Übergabeuhrzeit, not a copied spreadsheet heading. Its comment describes xsd:time and preserves the source's shipper-to-carrier context without claiming actual handover or a complete timestamp. issueDate describes document issuance, itemName is a name rather than a description, sourceDocumentType is a business-document type rather than a file format, and timeZoneOffset remains uninterpreted offset text. Original spreadsheet labels and paths remain verbatim in the mapping source rows.
