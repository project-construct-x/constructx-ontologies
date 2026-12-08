<a id="construct-x-person-core-module"></a>

# Construct-X Core-Modul Person

**Status:** Freigegebene Confluence-Kurzfassung<br>
**Version:** 0.2.1<br>
**Stand:** 8. Dezember 2026<br>
**Geltungsbereich:** `core/person`

Dieses Dokument ist die Veröffentlichungsquelle für die kompakte
Confluence-Modulseite. Es fasst die ausführliche Repository-Dokumentation
zusammen und führt keine neuen fachlichen oder technischen Regeln ein.

<a id="1-purpose"></a>

## 1. Zweck

Das Modul Person beschreibt intrinsische Kerndaten natürlicher Personen. Es trennt persönliche Merkmale von Kontaktmethoden, Adressen, Organisationsbeziehungen und fachlichen Rollen.

<a id="2-everyday-example"></a>

## 2. Alltagsbeispiel

> Anna Müller wird als Person mit ihrem Namen und Geburtsdatum beschrieben. Ihre Telefonnummer gehört zu einem ContactPoint, ihre Unternehmenszugehörigkeit zu einer Membership und ihre Personalnummer zu einer Identifier-Ressource.

Eine Telefonnummer kann sich ändern, ohne die Personenkerndaten oder eine Mitgliedschaft umzustrukturieren.

<a id="3-scope-and-boundaries"></a>

## 3. Umfang und Abgrenzung

Das Modul umfasst vollständige Namen und Namensbestandteile, Geburtsangaben, `hasSexClassification`, `hasGenderClassification`, Staatsangehörigkeit, strukturierte Kennungen und einen offenen Verweis auf Identitätsnachweise. Es umfasst keine E-Mail-Adressen, Telefonnummern, Adressbestandteile, Mitgliedschaften, Beschäftigungsverhältnisse, Projektrollen, internen Nachweisstrukturen oder ein Ortsmodell.

<a id="4-model-overview"></a>

## 4. Modellübersicht

```text
Agent
  +-> Person
        +-> Namens- und Geburtsangaben
        +-> sex / gender
        +-> citizenship -> Country
        +-> adms:identifier -> Identifier
        +-> hasIdentityEvidence -> externe Nachweisressource
```

Contact, Address und Organization können auf eine Person verweisen, bleiben aber eigenständige Module.

<a id="5-key-classes-and-relationships"></a>

## 5. Zentrale Klassen und Beziehungen

| Begriff | Bedeutung in Alltagssprache |
| --- | --- |
| `Person` | Reale natürliche Person und Unterklasse von `Agent` |
| `fullName` | Vollständiger Anzeigename |
| `givenName` / `familyName` | Vor- und Familienname |
| `birthDate` / `birthPlaceName` | Geburtsdatum und Geburtsort als Text |
| `hasSexClassification` | Für den Datenaustausch verwendete Klassifikation |
| `hasGenderClassification` | Geschlechtsidentität oder entsprechende Klassifikation |
| `isCitizenOf` | Rechtliche Zugehörigkeit zu einem Staat |
| `hasIdentityEvidence` | Offener Verweis auf eine Nachweisressource |

<a id="6-validation-in-plain-language"></a>

## 6. Validierung in Alltagssprache

Jede Person benötigt mindestens einen vollständigen Namen und einen Vornamen. Textwerte dürfen nicht leer sein. Ein Geburtsdatum muss ein vollständiges Kalenderdatum sein; `hasSexClassification` und `hasGenderClassification` verwenden die freigegebenen Vokabulare. Die Staatsangehörigkeit verweist auf Länderressourcen, und Kennungen folgen den gemeinsamen Identifier-Anforderungen.

> Der Geburtswert „1985“ ist ungültig, weil ein vollständiges Datum erwartet wird. Das Geburtsdatum kann fehlen, wenn der Anwendungsfall es nicht verlangt.

<a id="7-dependencies"></a>

## 7. Abhängigkeiten

`Person` spezialisiert `Agent` aus `core/agent`. Kennungen werden durch das importierte Shape aus `core/identifier` geprüft. Die Staatsangehörigkeit verwendet Länderreferenzdaten; für `hasSexClassification` und `hasGenderClassification` bestehen separat versionierte Vokabulare. FOAF und SEMIC dienen als externe Referenz- und Alignment-Quellen.

<a id="8-version-status-and-artifacts"></a>

## 8. Version, Status und Artefakte

| Eigenschaft | Wert |
| --- | --- |
| Repository-Status | Entwurf; fachlich geprüft und umgesetzt |
| Version | `0.2.1` |
| Ontologie-IRI | `https://w3id.org/constructx/person` |
| Präfix | `conx-person` |

- [Ontologie](https://w3id.org/constructx/person/0.2.1)
- [Core Shapes](https://w3id.org/constructx/shapes/person/core/0.3.0)
- [HTML-Dokumentation](https://project-construct-x.github.io/constructx-ontologies/modules/core/person/docs/person.html)
- [Vollständiges Personenbeispiel](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/tests/valid/complete-person.ttl)
- [Änderungsprotokoll](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/CHANGELOG.md)

<a id="9-further-documentation"></a>

## 9. Weiterführende Dokumentation

- [Umfang und Kompetenzfragen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/02_scope-and-competency-questions.md)
- [Quellenanalyse](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/01_source-analysis.md)
- [Konzeptmodell](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/03_concept-model.md)
- [Modulabgrenzung](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/04_module-boundaries.md)
- [Begriffskatalog](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/05_term-catalog.md)
- [SHACL-Anforderungen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/06_shacl-requirements.md)
- [Core Shapes](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/07_core-shapes.md)
- [Konzeptdiagramm](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/person/docs/08_concept-diagram.md)
