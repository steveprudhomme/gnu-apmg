# Sources publiques des vocabulaires

[English](README.en.md)

Ces fichiers sont des données publiques, sans photos ni observations privées.
Leurs licences restent distinctes de la GPL du code.

## IPTC Media Topics

Copyright IPTC, International Press Telecommunications Council.
Licence : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Source : [serveur officiel IPTC](https://cv.iptc.org/newscodes/mediatopic/).
Version annoncée : 30 septembre 2026. Le JSON multilingue original est conservé.
Après fermeture des connexions HTTPS locales, la récupération a utilisé le service HTTP officiel.
Une empreinte SHA-256 fige le contenu reçu ; elle ne constitue pas une signature de l’éditeur.

## Getty Art & Architecture Thesaurus

Contains information from the J. Paul Getty Trust, Getty Research Institute, Art & Architecture Thesaurus, which is made available under the ODC Attribution License.

Licence : [ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/).
Référence : [conditions et citation Getty](https://www.getty.edu/research-conservation/tools-databases/vocabularies/data-services/).
Les requêtes SPARQL, un langage de consultation de données liées, et les réponses sont conservées.
La sélection n’est pas exhaustive.

## Provenance et transformations

Le [fichier de provenance](provenance.json) donne les URL, licences, dates et empreintes de chaque source.
Les réponses invalides ou incomplètes ont été rejetées avant import.
GNU APMG sélectionne les langues française et anglaise, puis produit des présentations JSON, SKOS, Markdown et HTML.
SKOS représente les concepts et leurs relations.
Les objets Getty ont été choisis après examen des homonymes.
Les noms français Getty sont des traductions éditoriales séparées des libellés officiels.
Aucune équivalence IPTC–Getty n’est inventée.

La reconstruction hors ligne utilise `python scripts/build_taxonomy.py` depuis la racine.
Le contrôle sans écriture utilise `python scripts/build_taxonomy.py --check`.
Une mise à jour exige une revue de la licence, de la date, du contenu et de l’empreinte.
Les sources figées ne doivent pas être remplacées silencieusement.
Consultez les [exceptions documentaires](../../docs/redaction/exceptions.md).
