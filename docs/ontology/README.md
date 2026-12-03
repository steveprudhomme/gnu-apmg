# Comprendre le vocabulaire

[English](README.en.md)

Une taxonomie classe des sujets. Un concept est un sujet identifié par une adresse stable et un libellé.
GNU APMG combine des vocabulaires publics sans les fusionner.

| Source figée | Contenu |
| --- | --- |
| IPTC Media Topics, 30 septembre 2026 | 1 394 concepts : 1 059 actifs et 335 retirés |
| Getty AAT | Sélection de 22 concepts d’objets et de nature |
| Vues personnelles GNU APMG | 17 collections de consultation, sans changer les parents officiels |

Parmi les concepts IPTC actifs, 37 n’ont pas de libellé français source. Leur anglais est affiché sans traduction officielle inventée.
Les traductions françaises Getty sont éditoriales et séparées des libellés officiels anglais.
SKOS est un modèle pour représenter concepts, libellés et relations ; ce n’est pas un vocabulaire universel.

## Consulter et choisir

- [Tutoriel de consultation](../tutorial/taxonomie.md).
- [Guide des photos personnelles](TAXONOMIE-PERSONNELLE.md).
- [Catalogue local filtrable](catalogue.html) : colonnes française et anglaise, parents et identifiants.
- [Catalogue IPTC généré](IPTC-CATALOGUE.md) et [aide anglaise](IPTC-CATALOGUE.en.md).
- [Sélection Getty générée](GETTY-SELECTION.md) et [aide anglaise](GETTY-SELECTION.en.md).
- [Sources et licences](../../third_party/vocabularies/README.md).

Les deux catalogues Markdown sont générés par `scripts/build_taxonomy.py` ; leurs données et libellés officiels restent sous son contrôle.
Les [exceptions documentaires](../redaction/exceptions.md) expliquent ce choix.
Leurs libellés anglais sont déjà présents dans les lignes ou colonnes officielles.

La [revue](../tutorial/revue-mots-cles.md) propose des candidats lexicaux puis conserve vos décisions.
L’[export XMP](../tutorial/export-xmp.md) transporte les mots-clés acceptés sur des copies.
Cela ne crée ni équivalence automatique entre vocabulaires ni graphe de relations entre photos.
`transport.ttl` reste un exemple historique local ; ses identifiants ne sont pas des identifiants IPTC ou Getty.
