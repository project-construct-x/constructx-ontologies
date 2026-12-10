# Delivery: Scope and Competency Questions

**Status:** Implemented draft; normative MVP contract
**Version:** 0.9.0
**As of:** 3 November 2026
**Scope:** Domain module Delivery; Construct-X Core modules remain unchanged.

## 1. Scope
Deliveries with at least one delivery-specific Item, optional shipments, direct header fields and Core participations. Delivery type and status remain literals. Documents and additional VSO properties are optional. TransportStage holds its own transport texts and driver participations; transportMeansType describes individual TransportMeans.

## 2. Competency Questions
- Which Items belong to a delivery, and in what quantities?
- Which Shipment transports which Item of that delivery?
- Who is the Client, Buyer, Receiver, Supplier or Carrier in the relevant context?
- Which person drives in a TransportStage, and which vehicle is explicitly assigned?
- Which type and identifier describe each transport means, including a separate trailer?
- What route, distance, travel time, cycle or status text is recorded for a stage?
- Which address applies to a Location or specific Participation?
- Which number identifies the delivery, and which identifies its document?
- What was actually delivered, and which time window was planned?
- Which order or order-line number is referenced by an Item?

## 3. Example
Two deliveries of the same material create two delivery-specific Items. They may share an article identifier but carry their own quantities. They are not equated through owl:sameAs.

## 4. Exclusions
No DeliveryNoteLine, ReceiptAdvice model, industry profiles, automatic UBL transformation, status history or legal interpretation of signatures. Transport text does not create calculated routes, durations or machine-interpreted transport modes.
