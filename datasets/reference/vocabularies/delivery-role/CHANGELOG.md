# Changelog

## Delivery Compatibility Follow-up - 2026-12-08

- Updated the declared Participation dependency to the existing Core version 0.3.1 and documentation to the general CommissioningPartyRole name.
- No changes to role IRIs, role data, source provenance or Core files; the independent vocabulary remains draft 0.1.0.

<a id="fahrerergänzung-im-entwurf-010---2026-11-03"></a>

## Driver Addition in Draft 0.1.0 - 2026-11-03

- Added DriverRole as the ninth domain role, with German and English labels, definitions, and distinctions from PickupPartyRole and CarrierRole.
- Explicit domain addition without a fabricated Excel row; the eight existing source mappings remain unchanged.
- Used in the Delivery module: Person as participant, TransportStage as context, and an optional vehicle assignment on the driver participation. Core unchanged.

## Namespace Migration - 2026-10-27

- Migrated the active namespace and artifacts to delivery-role; source labels and source IRIs are retained.
- Used in Delivery module 0.9.0. Core unchanged; no owl:sameAs assertion to the former domain document class.

## 0.1.0 - 2026-10-06

- Added eight roles substantiated by the 1Lieferschein catalog as a separate SKOS vocabulary.
- Added German and English labels, definitions, and scope boundaries.
- Documented Excel rows, original labels, and unchanged source paths for each role.
- Reused the Participation Core contract; no changes to the general role vocabulary.
