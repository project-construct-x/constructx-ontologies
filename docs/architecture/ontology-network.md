<a id="ontologienetzwerk"></a>

# Ontology Network

This distribution contains the cross-domain Core ontologies of Construct-X
and the Delivery domain ontology.
Ontology axioms, SHACL shapes, instance examples and reference data remain
separate so they can be maintained and validated independently.

<a id="aufbau"></a>

## Structure

- `modules/core/` contains the Core modules listed in the [module index](../README.md).
- `modules/domain/delivery/` contains the Delivery module and its Core integrations.
- `datasets/reference/` contains their controlled vocabularies and administrative reference data.
- `profiles/construct-x/vso-isoprops/` contains the validation dependency used by Status conditions.
- `network/` records external references and validation dependencies.

<a id="aktuelle-module"></a>

## Current Modules

Address, Agent, Contact, Contract, Document, [Georeferencing](../../modules/core/georeferencing/docs/00_index.md), Identifier, Organization,
Participation, Person, Status and VSO are included. Their versions and registered artifacts
are listed in the [generated overview](../generated/module-overview.md).

[Delivery](../../modules/domain/delivery/docs/00_index.md) 0.9.0 reuses these
Core contracts for actors, participation, contacts, locations, identifiers,
documents and property assignments. Its domain-specific role and feature
vocabularies accompany the ontology. Domain w3id redirects are separate from
publishing these source files and their HTML/PDF documentation on GitHub Pages.

For example, Person and Organization specialize Agent. Participation connects
an Agent to a role in a context. A Status can identify that Agent as its reporter
and use a VSO property assignment as a condition.

<a id="aktuelle-profile"></a>

## Supporting Validation Profile

The [VSO/ISOProps profile](../../profiles/construct-x/vso-isoprops/docs/00_index.md)
checks property definitions, literal datatypes and allowed units. The Status
validator composes these rules with the Status and VSO shapes, scoped to Status
conditions. It does not impose global ISOProps rules on unrelated assignments.

<a id="oeffentliche-iris"></a>

## Public IRIs

All Core ontologies use `https://w3id.org/constructx/{module}`. For example, Person and Organization refer to `https://w3id.org/constructx/agent#Agent`. Each module with Core validation rules publishes them at `https://w3id.org/constructx/shapes/{module}/core`. Each module manifest records the exact graph versions. See the [namespace and IRI concept](construct-x-namespace-konzept.md).

<a id="repository-dokumentation-und-confluence"></a>

## Repository Documentation and Confluence

Versioned technical decisions are maintained in the repository. German
Confluence overviews introduce each Core module using the same chapter
structure and accessible examples; they link to the detailed documentation.
