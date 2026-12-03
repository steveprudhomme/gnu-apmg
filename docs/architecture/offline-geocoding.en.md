# Local geocoding: future design

[Français](offline-geocoding.md)

Geocoding turns a position or address into location information.
This module is not implemented in GNU APMG 0.3.0a3.
No geocoding command is available.

Photo GPS estimates the capture position. It does not necessarily describe the visible location.
A nearby populated point does not prove a street address.
A future suggestion must retain method, precision, uncertainty and source date.

The design prefers local OpenStreetMap data.
A self-hosted Nominatim service remains an option to study, including storage and maintenance costs.
No private coordinates should be sent to the public service.
Service conditions must be checked when use is considered.

Read the [official Nominatim policy](https://operations.osmfoundation.org/policies/nominatim/), [privacy](../../PRIVACY.en.md) and the [roadmap](../../ROADMAP.md).
