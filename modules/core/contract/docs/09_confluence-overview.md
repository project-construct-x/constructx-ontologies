# Construct-X Core-Modul Contract

**Status:** Umgesetzt, Entwurf\
**Version:** 0.2.1\
**Stand:** 8. Dezember 2026\
**Geltungsbereich:** `core/contract`

## 1. Zweck

Das Modul beschreibt einen Vertrag zwischen einem Auftraggeber und einem Auftragnehmer. Für jeden Vertrag lässt sich abfragen, wer ihn mit wem geschlossen hat und zu welchem Projekt er gehört. Direkte Unterverträge bilden die Vertragskette, Vertragsarten beschreiben die einzelnen Vereinbarungen.

## 2. Alltagsbeispiel

Die Stadt Lindenfeld beauftragt Nordbau mit dem Bau einer Schule. Nordbau vergibt die Elektroplanung an das Büro Lichtplan. Nordbau ist beim Bauvertrag Auftragnehmer und beim Planungsvertrag Auftraggeber. Beide Verträge haben jeweils zwei eigene Vertragsbeteiligungen.

| Vereinbarung | Auftraggeber | Auftragnehmer | Vertragsart |
| --- | --- | --- | --- |
| Bau der Schule | Stadt Lindenfeld | Nordbau | Bauvertrag |
| Elektroplanung | Nordbau | Lichtplan | Planungsvertrag |

## 3. Umfang und Abgrenzung

Der Vertragskern erfasst die Vereinbarung, ihre beiden Parteien sowie Projektbezug, Vertragsarten und direkte Unterverträge. Ein Projekt kann über seine IRI verknüpft werden. Für seine fachliche Beschreibung ist der Anbieter der Projektdaten zuständig. Vertragsnummern, Vertragsunterlagen und Statusangaben können die jeweiligen Core-Module ergänzen.

## 4. Modellübersicht

```text
Bauvertrag ── hasSubcontract ──► Planungsvertrag für die Elektroplanung
Planungsvertrag ── hasContractType ──► Planungsvertrag (Vokabularwert)
Planungsvertrag ── hasProjectContext ──► Schulneubau
Planungsvertrag ── hasContractParticipation ──► Vertragsbeteiligung von Nordbau
Planungsvertrag ── hasContractParticipation ──► Vertragsbeteiligung des Büros
Vertragsbeteiligung von Nordbau ── hasContext ──► Planungsvertrag
Vertragsbeteiligung des Büros ── hasContext ──► Planungsvertrag
```

## 5. Zentrale Klassen und Beziehungen

| Begriff | Bedeutung im Beispiel |
| --- | --- |
| `Contract` | Der Planungsvertrag zwischen Nordbau und Lichtplan. |
| `ContractParticipation` | Die Zuordnung einer der beiden Parteien zu ihrer Rolle in diesem Vertrag. |
| `hasParticipant` und `hasRole` | Benennen den Akteur und seine Rolle, etwa Nordbau als Auftraggeber der Elektroplanung. |
| `hasContractParticipation` | Der Vertrag verweist auf seine Auftraggeber- oder Auftragnehmerbeteiligung. Diese Beziehung ist eine Untereigenschaft von `hasParticipation`. |
| `hasContext` | Die Vertragsbeteiligung nennt den Vertrag, für den die Rolle gilt. |
| `hasParticipation` | Allgemeiner Verweis auf eine Beteiligung, etwa auf eine zusätzlich beratende Ingenieurin. |
| `hasSubcontract` / `isSubcontractOf` | Vom Bauvertrag zum direkten Untervertrag und in Gegenrichtung. Eine Richtung genügt als Eingabe. |
| `ContractType` / `hasContractType` | Ein Vertrag kann mehrere Vertragsarten haben, etwa Bauvertrag und Planungsvertrag. |
| `hasProjectContext` | Der Vertrag verweist direkt auf den Schulneubau. |

## 6. Validierung in Alltagssprache

Jeder Vertrag braucht genau einen Auftraggeber und genau einen davon verschiedenen Auftragnehmer. Eine zusätzlich beteiligte Ingenieurin kann mit einer gewöhnlichen Beteiligung erfasst werden. Trägt dieselbe Stadt beide Parteirollen oder wird ein zweiter Auftragnehmer erfasst, meldet die Prüfung einen Fehler. Das gilt auch, wenn ein Vertrag über einen oder mehrere Schritte wieder sein eigener Untervertrag wäre.

## 7. Abhängigkeiten

Contract importiert die Ontologie Participation in Version 0.3.1. So verwendet eine Vertragsbeteiligung direkt deren Beziehungen `hasParticipant` für den Akteur und `hasRole` für seine Rolle. Die Contract-Prüfregeln importieren separat die Participation-Prüfregeln in Version 0.3.1. Der Akteursbegriff stammt aus Agent 0.1.1, die Werte für Auftraggeber und Auftragnehmer aus dem Rollenvokabular 0.3.0. Für den Auftraggeber gilt `CommissioningPartyRole`. Das [Vertragsarten-Vokabular](https://github.com/project-construct-x/constructx-ontologies/blob/main/datasets/reference/vocabularies/contract-type/README.md) 0.2.0 enthält sieben zweisprachige Werte.

## 8. Version, Status und Artefakte

Die [Ontologie](https://w3id.org/constructx/contract/0.2.1) liegt als Entwurf in Version 0.2.1 vor. Die [Prüfregeln](https://w3id.org/constructx/shapes/contract/core/0.3.0) haben die Version 0.3.0. Die [HTML-Referenz](https://project-construct-x.github.io/constructx-ontologies/modules/core/contract/docs/contract.html) erläutert die Ontologie.

## 9. Weiterführende Dokumentation

- [Schulbau-Beispiel mit Bauvertrag und Elektroplanung](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contract/examples/school-subcontracts.ttl)
- [Fachliches Modell](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contract/docs/03_concept-model.md)
- [Prüfanforderungen mit Fehlerbeispielen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contract/docs/06_shacl-requirements.md)
- [Dokumentationsverzeichnis](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contract/docs/00_index.md)
