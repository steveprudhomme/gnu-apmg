# Public vocabulary sources

[Français](README.md)

These files are public data without photos or private observations.
Their licences remain separate from the code's GPL.

## IPTC Media Topics

Copyright IPTC, International Press Telecommunications Council.
Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Source: [official IPTC server](https://cv.iptc.org/newscodes/mediatopic/).
Declared version: 30 September 2026. The original multilingual JSON is preserved.
After local HTTPS connections closed, retrieval used the official HTTP service.
A SHA-256 fingerprint fixes the received content; it is not a publisher signature.

## Getty Art & Architecture Thesaurus

Contains information from the J. Paul Getty Trust, Getty Research Institute, Art & Architecture Thesaurus, which is made available under the ODC Attribution License.

Licence: [ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/).
Reference: [Getty conditions and citation](https://www.getty.edu/research-conservation/tools-databases/vocabularies/data-services/).
SPARQL queries, a linked-data query language, and responses are preserved.
The selection is not exhaustive.

## Provenance and transformations

The [provenance file](provenance.json) gives URLs, licences, dates and fingerprints for each source.
Invalid or incomplete responses were rejected before import.
GNU APMG selects French and English, then produces JSON, SKOS, Markdown and HTML presentations.
SKOS represents concepts and their relationships.
Getty objects were selected after examining identical words with different meanings.
Getty French names are editorial translations separate from official labels.
No IPTC–Getty equivalence is invented.

Offline rebuilding uses `python scripts/build_taxonomy.py` from the root.
The check without writing uses `python scripts/build_taxonomy.py --check`.
An update requires review of licence, date, content and fingerprint.
Frozen sources must not be replaced silently.
Read the [documentation exceptions](../../docs/redaction/exceptions.en.md).
