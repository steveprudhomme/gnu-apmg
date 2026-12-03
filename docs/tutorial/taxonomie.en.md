# Find a vocabulary concept

[Français](taxonomie.md)

A concept is a subject with a stable identifier and definition.
This tutorial consults public vocabularies; it reads no photos.
Prerequisite: Python available from the project root.

1. Open the [filterable local catalogue](../ontology/catalogue.html).

   Expected result: French and English columns, parents and identifiers are visible.

2. Search for `mariage`.

   Expected result: results distinguish ceremony and institution by identifier.

3. Read the selected concept's definition.

   Expected result: its meaning matches your need without merging identical words with different meanings.

4. Consult the Getty example in PowerShell.

   ```powershell
   python -X utf8 -m photosemantique.taxonomy planeur --source getty
   ```

   Expected result: `gliders (aircraft)` retains Getty identifier `300211102`.

5. Check catalogue reproducibility.

   ```powershell
   python -X utf8 scripts/build_taxonomy.py --check
   ```

   Expected result: generated files match frozen sources without modification.

Without `--check`, the command rebuilds generated files; this is unnecessary for concept consultation.
Sources and their fingerprints are preserved in [vocabulary provenance](../../third_party/vocabularies/README.en.md).
Official labels remain unchanged. Getty separates editorial French translations from official English names.

| Symptom | Action | Result to check |
| --- | --- | --- |
| Ambiguous word | Read the definition and parents. | The selected meaning is justified. |
| French missing | Consult the available English label. | No official translation is invented. |
| Retired concept | Keep it for history only. | New choices use active concepts. |
| `--check` fails | Inspect differences and provenance. | No generated file is corrected manually. |

Read the [personal guide](../ontology/TAXONOMIE-PERSONNELLE.en.md), [review](revue-mots-cles.en.md) and [catalogue exceptions](../redaction/exceptions.en.md).
