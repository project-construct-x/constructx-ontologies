<a id="construct-x-address-core-module"></a>

# Construct-X Core-Modul Address

**Status:** Freigegebene Confluence-Kurzfassung<br>
**Version:** 0.3.1<br>
**Stand:** 8. Dezember 2026<br>
**Geltungsbereich:** `core/address`

Dieses Dokument ist die Veröffentlichungsquelle für die kompakte
Confluence-Modulseite. Es fasst die ausführliche Repository-Dokumentation
zusammen und führt keine neuen fachlichen oder technischen Regeln ein.

<a id="1-purpose"></a>

## 1. Zweck

Das Modul Address beschreibt strukturierte Adressen und ihre Zuordnung zu Personen, Organisationen oder anderen Ressourcen. Eine Adresse wird unabhängig von ihrem Verwendungszweck gespeichert; die Nutzung als Liefer-, Rechnungs- oder Geschäftsadresse wird an der Zuordnung festgehalten.

<a id="2-everyday-example"></a>

## 2. Alltagsbeispiel

> Ein Bauunternehmen verwendet dieselbe Adresse für Lieferungen und Rechnungen. Die Adresse wird einmal angelegt. Zwei Rollen an der Zuordnung beschreiben, wofür sie genutzt werden kann.

So werden widersprüchliche Kopien derselben Straße, Hausnummer und Postleitzahl vermieden.

**Baustellenzufahrt ohne Postadresse:** Im [Nordtor-Beispiel](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/georeferencing/examples/north-gate.ttl) verweist die Standortzuordnung mit `hasGeoReference` auf die vermessene Torschwelle. Das beantwortet die Frage: „Wo ist die Zufahrt?“ Die Modellrevision verweist dagegen mit `hasGeoReferencing` auf ihren Koordinatenbezug: „Wie ist das Modell auf der Baustelle eingemessen?“ Beide verwenden dasselbe Baustellen-Koordinatensystem. Die Schwelle liegt 1,25 m über dem lokalen Höhenfestpunkt, der Modellursprung nur 0,50 m. Eine Postadresse kann später ergänzt werden; GPS-Koordinaten werden daraus nicht abgeleitet.

<a id="3-scope-and-boundaries"></a>

## 3. Umfang und Abgrenzung

Das Modul umfasst strukturierte Adressbestandteile, Standortzuordnungen, Zuordnungsrollen, Länder, Verwaltungsgebiete und die Verknüpfung einer Standortzuordnung mit einer Geoposition. Es definiert keine Kontaktkanäle, kein Koordinatenreferenzsystem, keine Personen- oder Organisationsstammdaten und keine länderspezifischen Postregeln.

„Abteilung“, „zu Händen“ und „c/o“ sind keine Eigenschaften eines Standorts. Für eine konkrete Zustellung kann das optionale Modul Delivery Instructions (nicht Teil der Core-Distribution) diese Angaben an der Zuordnung ergänzen. Eine reine Baustellenzufahrt benötigt sie nicht.

<a id="4-model-overview"></a>

## 4. Modellübersicht

```text
Ressource -> LocationAssignment -> Address
                 |
                 +-> geografische Referenz (z. B. die vermessene Torschwelle)
                 +-> LocationRole

Address -> Country
        -> AdministrativeArea
```

`LocationAssignment` beantwortet die Frage „für wen und zu welchem Zweck?“, `Address` die Frage „wie lautet die Adresse?“.

<a id="5-key-classes-and-relationships"></a>

## 5. Zentrale Klassen und Beziehungen

| Begriff | Bedeutung in Alltagssprache |
| --- | --- |
| `Address` | Strukturierte Adresse |
| `LocationAssignment` | Verknüpft eine Ressource mit Adresse, Geoposition oder beidem |
| `LocationRole` | Zweck der Zuordnung, etwa Lieferadresse |
| `Country` | Land aus dem Referenzdatensatz |
| `AdministrativeArea` | Verwaltungsgebiet innerhalb eines Landes |
| `hasAssignedAddress` | Verknüpft die Zuordnung mit der Adresse |
| `hasLocationRole` | Gibt einen oder mehrere Verwendungszwecke an |
| `hasBroaderAdministrativeTerritory` | Verknüpft ein Verwaltungsgebiet mit dem direkt übergeordneten Gebiet, etwa Nordrhein-Westfalen mit Deutschland. |
| `hasGeoReference` | Verweist auf die Geoposition der Zuordnung, etwa die Lage eines Baustellentors. Der Typ der Zielressource bleibt offen. |

<a id="6-validation-in-plain-language"></a>

## 6. Validierung in Alltagssprache

Eine Standortzuordnung ist nur vollständig, wenn sie mindestens eine Rolle besitzt und eine Adresse, eine Geoposition oder beides angibt. Pro Zuordnung ist jeweils höchstens eine Adresse und eine Geoposition zulässig. Felder mit höchstens einem Wert dürfen keine widersprüchlichen Mehrfachwerte enthalten. Verknüpfte Rollen und Gebiete müssen Ressourcen sein.

> Ein Baustellentor kann allein über eine Geoposition erfasst werden. Für einen postalischen Kontakt oder die rechtliche Anschrift einer Organisation ist eine Adresse erforderlich.

<a id="7-dependencies"></a>

## 7. Abhängigkeiten

Das Modul besitzt keine verpflichtende Abhängigkeit von einem anderen Construct-X Core-Modul. Adressrollen sowie ISO- und NUTS-Gebiete werden separat als Referenzdaten versioniert. Contact, Person und Organization können das Adressmodell wiederverwenden, ohne seine Begriffe zu kopieren.

<a id="8-version-status-and-artifacts"></a>

## 8. Version, Status und Artefakte

| Eigenschaft | Wert |
| --- | --- |
| Repository-Status | Entwurf; fachlich geprüft und umgesetzt |
| Version | `0.3.1` |
| Ontologie-IRI | `https://w3id.org/constructx/address` |
| Präfix | `conx-addr` |

- [Ontologie](https://w3id.org/constructx/address/0.3.1)
- [Core Shapes](https://w3id.org/constructx/shapes/address/core/0.3.1)
- [HTML-Dokumentation](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/docs/address.html)
- [Vollständiges Datenbeispiel](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/examples/rub-address.ttl)
- [Änderungsprotokoll](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/CHANGELOG.md)

<a id="9-further-documentation"></a>

## 9. Weiterführende Dokumentation

- [Umfang und Kompetenzfragen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/02_scope-and-competency-questions.md)
- [Quellenanalyse](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/01_source-analysis.md)
- [Konzeptmodell](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/03_concept-model.md)
- [Modulabgrenzung](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/04_module-boundaries.md)
- [Begriffskatalog](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/05_term-catalog.md)
- [SHACL-Anforderungen](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/06_shacl-requirements.md)
- [Core Shapes](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/07_core-shapes.md)
- [Konzeptdiagramm](https://github.com/project-construct-x/constructx-ontologies/blob/main/modules/core/address/docs/08_concept-diagram.md)
