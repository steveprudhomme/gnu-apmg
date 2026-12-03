# Préparer une image et obtenir des propositions

[English](phase-2.en.md)

La Phase 2 est expérimentale dans GNU APMG 0.3.0a3.
La vision propose une description et des objets. La reconnaissance optique de caractères (OCR) propose du texte.
Aucune proposition n’est confirmée automatiquement.

Prérequis : [installation Phase 2](../../INSTALL.md), modèles locaux et copie d’image privée.
Les commandes utilisent PowerShell à la racine du projet. Les chemins sont fictifs.

![Une copie produit un dérivé, puis des propositions de vision et de texte séparées.](../images/phase2-pipeline.svg)

## Analyser une copie

1. Exécutez l’analyse dans un nouveau dossier privé.

   ```powershell
   & .\scripts\Invoke-Phase2.ps1 -SourceFile 'D:\Photos\essai.heic' -OutputDirectory 'D:\EtatPrive\essai-001' -Vision -Ocr
   ```

   Résultat attendu : `prepared`, `vision.jsonl` et `ocr.jsonl` apparaissent si chaque traitement réussit.

2. Vérifiez le bilan de chaque traitement.

   Résultat attendu : chaque étape terminée indique `completed` ; une erreur reste un échec à examiner.

3. Conservez les fichiers produits dans ce dossier privé.

   Résultat attendu : aucune photo ni analyse ne figure dans Git.

Sans `-Vision -Ocr`, le script prépare seulement l’image.
Une exécution OCR sans texte peut produire un fichier vide. Cela ne prouve pas l’absence de texte visible.
Un dossier de sortie existant est refusé. Une nouvelle tentative exige un nouveau dossier.

## Comprendre le dérivé

Le dérivé est une image de travail : `prepared/image.png`, accompagnée de `manifest.json`.
La préparation applique l’orientation et réduit le grand côté à 1 600 pixels par défaut.
Elle crée un PNG RGB 8 bits sans réinjecter les métadonnées de la source.
Les profils disponibles sont convertis vers sRGB, un espace de couleurs courant.
Sans profil, le manifeste indique l’hypothèse sRGB.

Seule l’image principale d’un HEIF est traitée. Les images de plus de 50 millions de pixels sont refusées.
La fidélité HDR et les images secondaires ne sont pas garanties.
Le manifeste conserve les paramètres et les empreintes SHA-256, calculées sur les fichiers.

## Comprendre les modèles

La vision utilise le modèle local `qwen3-vl:8b` via Ollama sur `127.0.0.1:11434`.
Le programme exige la capacité vision et une empreinte de modèle stable.
Il ne télécharge pas un modèle pendant l’analyse.
L’OCR utilise `PP-OCRv5_mobile_det` et `latin_PP-OCRv5_mobile_rec` dans des dossiers locaux.
Les essais enregistrés utilisent le processeur et désactivent oneDNN pour contourner une erreur observée.
Le blocage des connexions Python durant l’OCR n’est pas un pare-feu du système.

Les propositions suivent le [schéma Phase 2](../../photosemantique/schemas/phase2-observation.schema.json).
Leur statut reste `suggested`. Leur confiance vaut `null`, faute d’étalonnage.
Les scores OCR bruts ne sont pas des probabilités fiables d’exactitude.

## Résultats enregistrés

| Essai | Résultat |
| --- | --- |
| Préparation HEIC | 10 dérivés sur 10 ; empreintes source inchangées |
| OCR de trois dérivés HEIC | 37 propositions à relire |
| Vision de trois dérivés HEIC | 2 réponses acceptées ; 1 réponse incomplète refusée |
| Durées de vision acceptée | 30,25 s et 16,43 s |
| Pic mémoire GPU total observé | 8 693 MiB ; autres applications incluses |

Ces résultats ne prouvent pas la qualité générale. Le petit échantillon ne permet pas un percentile fiable de durée.
Les bilans historiques des tests sont dans la [feuille de route](../../ROADMAP.md).

## Dépanner

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| Python Phase 2 absent | Suivez la préparation dans l’installation. | `.venv-phase2` est disponible. |
| Modèle absent ou refusé | Vérifiez le modèle local choisi. | Son nom et sa capacité vision correspondent. |
| `incomplete_response` | Gardez cet essai comme échec. | Aucune observation tronquée n’est acceptée. |
| Dérivé modifié | Préparez un nouveau dossier depuis la copie source. | Les empreintes du manifeste correspondent. |

Poursuivez avec la [revue des mots-clés](revue-mots-cles.md) ou l’[évaluation humaine](evaluation-recherche.md).
Le géocodage, les visages et la recherche vectorielle restent absents.
