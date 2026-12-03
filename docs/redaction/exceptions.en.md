# Understand preserved text

[Lire les règles de conservation en français](exceptions.md) · [Open the writing rules](README.en.md)

Plain-language rules cover all project documentation.
Some texts must remain faithful to their source.
Preserving them does not remove the need for a simple explanation.

| Text | Treatment |
| --- | --- |
| `COPYING` | Official GPLv3 text preserved. Guides explain its role without replacing it. |
| Copyright notices and licence template | Legal wording preserved. A bilingual explanation accompanies the template. |
| Archives in `docs/archive/` | Historical text preserved. Warnings and English companions explain its period. |
| Previous roadmap | Exact Git-text copy before reorganization. The current roadmap gives the next tasks. |
| Generated IPTC and Getty catalogues | Official labels and identifiers preserved. English help accompanies the lists. |
| Data in `third_party/vocabularies/` | Third-party sources and licences unchanged. They do not become a project translation. |
| JSON keys, commands and error codes | Software identifiers preserved. Human help explains them in both languages. |
| Generated PDF, HTML5, man and Info | Regenerated from DITA. Editorial fixes belong in DITA topics. |

The generated catalogues are `IPTC-CATALOGUE.md` and `GETTY-SELECTION.md` in `docs/ontology/`.
Regeneration must remain reproducible.
Editorial translations are never presented as official labels.

The resource kit does not contain full standards.
Its links are kept in the [resource inventory](resources.json).
The supplied script was not run.
Downloaded standards and grammars stay outside the repository.

The [review record](audit.en.md) separates automatic checks, editorial review and unperformed trials.
An exception preserves a source; it does not claim conformity.

Legacy LaTeX sources were removed after verification of the FOP PDF.
The `.texi` files are generated; only GNU Texinfo produces `.info` files.
