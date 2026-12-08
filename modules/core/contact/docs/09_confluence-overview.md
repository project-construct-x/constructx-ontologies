<a id="construct-x-contact-core-module"></a>

# Construct-X Core-Modul Contact

**Status:** Freigegebene Confluence-Kurzfassung<br>
**Version:** 0.3.1<br>
**Stand:** 8. Dezember 2026<br>
**Geltungsbereich:** `core/contact`

Dieses Dokument ist die Veröffentlichungsquelle für die kompakte
Confluence-Modulseite. Es fasst die ausführliche Repository-Dokumentation
zusammen und führt keine neuen fachlichen oder technischen Regeln ein.

<a id="1-purpose"></a>

## 1. Zweck

Das Modul Contact beschreibt, wie Personen, Organisationen und andere Ressourcen erreicht werden können. Es trennt einen Kontaktpunkt und seinen Zweck von konkreten Kontaktmethoden wie E-Mail, Telefon oder Website.

<a id="2-everyday-example"></a>

## 2. Alltagsbeispiel

> Die Buchhaltung eines Unternehmens ist bei Rechnungsfragen per E-Mail und Telefon erreichbar. „Buchhaltung“ ist der Kontaktpunkt; E-Mail-Adresse und Telefonnummer sind zwei zugehörige Kontaktmethoden.

Nutzung und Zweck werden getrennt vom eigentlichen Kontaktwert beschrieben.

<a id="3-scope-and-boundaries"></a>

## 3. Umfang und Abgrenzung

Das Modul umfasst Kontaktpunkte, Kontaktmethoden, Kanäle, Nutzungskontexte, Zwecke sowie optionale Angaben zu Plattform, Sprache und Erreichbarkeitszeiten. Es definiert keine Namen, Organisationsstrukturen, Adressbestandteile, Einwilligungen oder technischen Erreichbarkeitsprüfungen.

<a id="4-model-overview"></a>

## 4. Modellübersicht

```text
Kontaktierbare Ressource -> ContactPoint „Buchhaltung“
                              |       |
                              |       +-> Zweck: Rechnung
                              +-> ContactMethod -> Kanal: E-Mail
                              +-> ContactMethod -> Kanal: Telefon
```

Eine postalische Kontaktmethode verweist auf eine `LocationAssignment` mit genau einer strukturierten `Address`.

<a id="5-key-classes-and-relationships"></a>

## 5. Zentrale Klassen und Beziehungen

| Begriff | Bedeutung in Alltagssprache |
| --- | --- |
| `ContactPoint` | Kontaktpunkt für einen bestimmten Nutzungskontext |
| `ContactMethod` | Einzelne Kommunikationsmethode |
| `ContactChannel` | Kanal wie E-Mail oder Telefon |
| `ContactUsage` | Nutzung, etwa privat oder geschäftlich |
| `ContactPurpose` | Zweck, etwa Rechnung oder Unterstützung |
| `hasContactMethod` | Bündelt Methoden an einem Kontaktpunkt |
| `contactValue` | Enthält eine E-Mail-Adresse oder Telefonnummer |
| `usesLocationAssignment` | Verwendet eine vorhandene postalische Standortzuordnung |

<a id="6-validation-in-plain-language"></a>

## 6. Validierung in Alltagssprache

Jeder Kontaktpunkt benötigt mindestens eine Methode. Jede Methode besitzt genau einen freigegebenen Kanal und muss den dazu passenden Wert bereitstellen: Text für E-Mail und Telefon, eine IRI für Websites oder eine Standortzuordnung für postalischen Kontakt.

> Ein Website-Kanal mit einer Telefonnummer als einfachem Text ist ungültig. Eine Website-Methode mit einer Web-IRI erfüllt die Core-Anforderungen, auch wenn der Core nicht prüft, ob die Website erreichbar ist.

<a id="7-dependencies"></a>

## 7. Abhängigkeiten

Postalische Kontaktmethoden verweisen auf `core/address`. Kanal, Nutzung, Zweck und Plattform stammen aus separat versionierten Construct-X-Vokabularen. Schema.org und vCard dienen als externe Referenz- und Alignment-Quellen.

<a id="8-version-status-and-artifacts"></a>

## 8. Version, Status und Artefakte

| Eigenschaft | Wert |
| --- | --- |
| Repository-Status | Entwurf; fachlich geprüft und umgesetzt |
| Version | `0.3.1` |
| Ontologie-IRI | `https://w3id.org/constructx/contact` |
| Präfix | `conx-contact` |

- [Ontologie](https://w3id.org/constructx/contact/0.3.1)
- [Core Shapes](https://w3id.org/constructx/shapes/contact/core/0.5.0)
- [HTML-Dokumentation](https://project-construct-x.github.io/constructx-ontologies/modules/core/contact/docs/contact.html)
- [Gültiges Kontaktbeispiel](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/tests/valid/business-delivery-contact.ttl)
- [Änderungsprotokoll](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/CHANGELOG.md)

<a id="9-further-documentation"></a>

## 9. Weiterführende Dokumentation

- [Umfang und Kompetenzfragen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/02_scope-and-competency-questions.md)
- [Quellenanalyse](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/01_source-analysis.md)
- [Konzeptmodell](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/03_concept-model.md)
- [Modulabgrenzung](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/04_module-boundaries.md)
- [Begriffskatalog](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/05_term-catalog.md)
- [SHACL-Anforderungen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/06_shacl-requirements.md)
- [Core Shapes](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/07_core-shapes.md)
- [Konzeptdiagramm](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/contact/docs/08_concept-diagram.md)
