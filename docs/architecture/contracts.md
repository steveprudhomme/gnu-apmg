# Référence des échanges implémentés

[English](contracts.en.md)

Cette page décrit GNU APMG 0.3.0a3. Les anciens contrats de conception ne sont pas des interfaces livrées.
Une interface en ligne de commande (CLI) utilise les options ci-dessous.
Les mots `SOURCE`, `DB` et `SESSION` sont des paramètres à remplacer, pas des chemins réels.

## Inventaire

```text
python -m photosemantique scan SOURCE --db DB [--exiftool EXE] [--jsonl MANIFEST] [--no-exif]
python -m photosemantique report --db DB
```

Codes de sortie : `0` sans erreur, `2` pour un scan partiel, `1` pour une erreur fatale.
Le JSONL facultatif contient `path_local`, `asset_sha256`, `status`, `error_code` et `error_detail`.
JSONL signifie un enregistrement JSON par ligne. Les chemins et erreurs détaillées restent privés.
Les métadonnées sont dans `source_metadata`, avec leur valeur JSON et la version ExifTool.
La [migration SQL réelle](../../photosemantique/migrations/0001_inventory.sql) fait autorité pour les tables.

## Phase 2

```text
python -m photosemantique.phase2 prepare SOURCE --output DOSSIER
python -m photosemantique.phase2 vision DOSSIER --model MODELE --output FICHIER_JSONL
python -m photosemantique.phase2 ocr DOSSIER --detection MODELE_DETECTION_LOCAL --recognition MODELE_RECONNAISSANCE_LOCAL --output FICHIER_JSONL
```

La préparation produit `image.png` et `manifest.json`.
Les observations suivent le [schéma Phase 2 v1](../../photosemantique/schemas/phase2-observation.schema.json).
Elles conservent identifiant, photo, type, texte, outil, version, empreinte du modèle et du dérivé.
Le statut est toujours `suggested` et la confiance `null`.
L’OCR, la reconnaissance optique de caractères, conserve aussi les polygones en pixels du dérivé et les scores bruts.
Le code de sortie est `0` si le traitement technique réussit, `1` sinon.
`incomplete_response` désigne une réponse de vision tronquée refusée.

## Revue humaine

```text
python -m photosemantique.review create --input OBSERVATIONS --output SESSION [--prepared DERIVE]
python -m photosemantique.review apply SESSION --decisions LOT_JSON --actor ACTEUR
python -m photosemantique.review render SESSION
python -m photosemantique.review status SESSION
```

`--input` et `--prepared` sont répétables.
Le lot contient `version`, `batch_id`, `session_id`, `base_revision`, `catalogue_digest` et `decisions`.
Chaque décision contient `observation_id`, `action`, `concept_uris` et `note`.
`accept` exige des candidats proposés ; `correct` permet des concepts connus choisis manuellement ; `reject` ne contient aucun concept.
La transaction refuse entièrement un lot incohérent. Le même lot peut être rejoué sans doublon.
L’acteur n’est pas authentifié. La dernière décision par observation donne l’état courant.

## Export XMP

```text
python -m photosemantique.xmp_export plan --session SESSION --images IMAGES --output PLAN_JSON
python -m photosemantique.xmp_export export --session SESSION --images IMAGES --output DOSSIER_EXPORT
python -m photosemantique.xmp_export rollback DOSSIER_EXPORT
```

Le lot contient `files`, `backups` si nécessaire et `journal.json`.
Les champs écrits sont `dc:subject`, `lr:hierarchicalSubject` et `Iptc4xmpExt:AboutCvTerm`.
Les Media Topics ne deviennent pas des codes SubjectCode.
L’annulation restaure les compagnons dans le lot ; les copies de photos restent présentes.

## Évaluation et recherche

```text
python -m photosemantique.evaluation template --observations JSONL --output REFERENCES
python -m photosemantique.evaluation page --observations JSONL --references REFERENCES --output HTML
python -m photosemantique.evaluation score --observations JSONL --references REFERENCES --output RAPPORT
python -m photosemantique.search build --observations JSONL --output INDEX
python -m photosemantique.search query --index INDEX TEXTE [--kind object|description|text] [--limit 20]
```

`--observations` accepte plusieurs fichiers. La page accepte aussi `--prepared` avec plusieurs dossiers.
Les références restent séparées des décisions XMP.
La recherche indexe seulement les propositions ; son classement n’est pas une validation.
Les [tutoriels](../TUTORIEL.md) donnent des chemins fictifs et des résultats attendus.

## Consultation du vocabulaire

```text
python -m photosemantique.taxonomy QUERY [--source iptc|getty] [--include-retired]
```

Cette commande lit seulement les vocabulaires publics embarqués.
Elle n’attribue aucun mot-clé à une photo. Les [labels officiels](../ontology/README.md) restent inchangés.
