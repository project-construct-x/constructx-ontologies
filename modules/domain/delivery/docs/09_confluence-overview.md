# Delivery: Kurzfassung

**Status:** Entwurf, normativer Zielstand für das MVP
**Version:** 0.9.0
**Stand:** 10. Dezember 2026
**Geltungsbereich:** Domain-Modul Delivery; Core bleibt unverändert.

Diese Seite ist die Veröffentlichungsquelle für die kompakte Confluence-Modulseite. Sie führt keine neuen fachlichen oder technischen Regeln ein.

Die deutsche Veröffentlichungssprache ist als Ausnahme im [Dokumentationsindex](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/00_index.md#2-introduction-for-nontechnical-readers) festgehalten. Die Detaildokumentation ist englisch.

## 1. Zweck
Eine Lieferung unabhängig von ihrem Lieferschein beschreiben.

## 2. Alltagsbeispiel
Eine Baustelle bekommt 28,08 Tonnen Material. Das Item beschreibt Material und Menge, die Sendung den Transport, die Lieferung den gemeinsamen fachlichen Kontext.

## 3. Umfang und Abgrenzung
Lieferungskennung, Nummer, Art, Status, Datum, Zeitfenster, Items, Beteiligte, Orte und Referenzen. Keine Branchenprofile oder Rechnungsklassen. Ein optionaler Lieferschein bleibt ein separates Dokument.

## 4. Modellübersicht
```mermaid
flowchart TB
    D["Delivery<br/>Lieferung"] -->|hasItem 1..n| I["Item<br/>lieferbezogener Inhalt"]
    D -->|hasShipment 0..n| S["Shipment<br/>Sendung"]
    S -->|transportsItem 0..n| I
    I -->|hasDeliveredQuantity 0..1| Q["QuantitativeValue"]
    Q -->|hasUnit 1| U["QUDT Unit"]
    D -->|hasBuyerParticipation 0..n| P["Participation"]
    P -->|hasParticipant 1| A["Organization / Person"]
    P -->|hasContext 1| D
    D -->|hasDocumentReference 0..n| R["DocumentReference"]
    R -->|referencesDocument| DOC["Document<br/>optionaler Lieferschein"]
```

## 5. Zentrale Klassen und Beziehungen
Delivery hat Items und optionale Shipments. Shipment transportiert Items derselben Lieferung. Participation verbindet Kontext, Rolle und Akteur. Adresse und Kontakt bleiben Core-Konzepte; zusätzliche Merkmale verwenden VSO.

Der Auftraggeber ist über hasClientParticipation erreichbar: Delivery verbindet sich mit einer Participation in der vorhandenen CommissioningPartyRole. Diese Beteiligung verweist auf den beauftragenden Akteur und zurück auf dieselbe Lieferung. Auftraggeber und Käufer werden nicht automatisch gleichgesetzt.

TransportStage trägt das lesbare englische Label Transport stage und das deutsche Label Transportstufe. Die Transportstufe verbindet sich über hasDriverParticipation mit einer eigenen DriverRole-Beteiligung einer Core Person. Diese kann über hasAssignedTransportMeans Fahrzeuge derselben Stufe zugeordnet bekommen. Fahrer und Abholer bleiben getrennt; eine dauerhafte Verbindung zu Fahrzeug oder Spedition wird nicht behauptet. [Diagramm](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/diagrams/delivery-concept-model.md#5-driver-in-transport-context).

## 6. Validierung in Alltagssprache

Die Transportmittelart steht als `transportMeansType` direkt am TransportMeans, zum Beispiel `"LKW"`, `"Anhänger"`, `"Schiff"` oder `"Bahn"`. Optional, höchstens ein nicht leerer `xsd:string`, keine feste Werteliste. LKW und Anhänger erhalten getrennte Instanzen; die Fahrerzuordnung bleibt unverändert. [Beispiel mit vier Arten](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/03_concept-model.md#8-transport-means-type).


Fahrzeit, Distanz, Umlauf, Route und Transportstatus sind optionale Texte direkt an TransportStage: `travelTime`, `distance`, `transportCycle`, `route`, `transportStatus`. Pro Feld ist höchstens ein nicht leerer `xsd:string` zulässig. Einheiten und Plan-/Istzusätze bleiben im Text; keine automatische Berechnung oder strukturierte Touren-/Routenabbildung. Transportstatus ist Freitext ohne feste Werteliste und bleibt vom Lieferstatus getrennt; ein abgeschlossener Abschnitt setzt weder Lieferstatus noch Lieferdatum automatisch. [Beispiel](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/03_concept-model.md#7-transport-fields-as-literals).

Ein Item darf nicht gleichzeitig zwei Lieferungen gehören. Mengen brauchen Wert und Einheit. Ein Zeitfenster braucht beide Grenzen in zeitlicher Reihenfolge. Buyer-Verknüpfung und Buyer-Rolle müssen zusammenpassen. Lieferdatum und Belegdatum werden nicht gleichgesetzt.

Transportstufen gehören an Shipment oder Consignment, Übergabeangaben an Shipment und Zeitzonenangaben an die Adresse. Ansprechpartner und Kontierungsbezüge hängen an der Beteiligung oder am Standort. Allgemeine Referenzen, Beschreibungen und Bemerkungen bleiben vielseitig nutzbar; ihre Werte werden trotzdem geprüft. Die vier entsprechenden Domain-/Range-Warnungen in OntoLens sind bewusst dokumentierte Ausnahmen.

## 7. Abhängigkeiten
Address, Participation und Contact werden in Version 0.3.1 importiert, Person, Organization und Document in 0.2.1, Agent, Identifier und VSO in 0.1.1. Die Shape-Versionen sind separat festgelegt; die [Versionstabelle](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/04_module-boundaries.md#5-tested-core-editions) nennt die geprüften Stände. Referenzvokabulare sind Daten, keine neuen Core-Klassen. Die Beispiele verwenden die aktuellen w3id-Vokabulare sowie usesContactChannel, hasContactUsage, hasContactPurpose und hasDocumentType. Mengen verwenden schema:QuantitativeValue mit qudt:hasUnit. Core-Dateien bleiben unverändert.

## 8. Version, Status und Artefakte
Entwurf 0.9.0, Namespace `https://w3id.org/constructx/delivery#`.

Seit dem 10. Dezember 2026 verwenden auch die Mengen-, Gewichts- und Referenzbeziehungen durchgehend has-prefigierte IRIs. Es bleiben keine Bestandsausnahmen oder Alias-Properties im aktiven Modell. Vorhandene externe Daten und Abfragen müssen die sieben Umbenennungen aus der [Migrationstabelle](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/14_migration-0.9.md#8-relationship-iri-renames) übernehmen. Domains, Ranges und Kardinalitäten bleiben gleich.

- [T-Box](https://w3id.org/constructx/delivery/0.9.0)
- [Core Shapes](https://w3id.org/constructx/shapes/delivery/core/0.9.0)
- [HTML-Dokumentation](https://project-construct-x.github.io/constructx-ontologies/modules/domain/delivery/docs/delivery.html)
- [MWS-Beispiel](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/examples/LS%20MWS.ttl)
- [Änderungsprotokoll](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/CHANGELOG.md)

Die GitHub- und Pages-Dateien werden getrennt von den w3id-Weiterleitungen veröffentlicht. Ein GitHub-Push richtet diese Weiterleitungen nicht automatisch ein.

## 9. Weiterführende Dokumentation
[Konzeptmodell](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/03_concept-model.md), [Core-Shape-Referenz](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/07_core-shapes.md), [Rollen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/10_delivery-roles.md), [Fachentscheidungen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/11_domain-decisions.md), [Migration](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/14_migration-0.9.md), [Dokumentationsindex](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/domain/delivery/docs/00_index.md).
