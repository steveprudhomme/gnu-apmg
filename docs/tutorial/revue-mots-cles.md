# Relire les mots-clés proposés

[English](revue-mots-cles.en.md)

La revue associe vos choix à des concepts, c’est-à-dire des sujets identifiés dans un vocabulaire.
Elle utilise les analyses existantes sans relancer les modèles.
Prérequis : [Phase 2 préparée](phase-2.md) et fichiers JSONL privés.
Les commandes utilisent PowerShell à la racine du projet. Les chemins sont fictifs.

![Les propositions deviennent un brouillon, puis un import explicite conserve les décisions.](../images/keyword-review.svg)

## Créer la session

1. Créez une session dans un nouveau dossier privé.

   ```powershell
   & .\scripts\New-KeywordReview.ps1 -Observations @('D:\EtatPrive\photo-01-vision.jsonl', 'D:\EtatPrive\photo-01-ocr.jsonl') -PreparedDirectory @('D:\EtatPrive\photo-01-prepared') -SessionDirectory 'D:\EtatPrive\revue-001' -Open
   ```

   Résultat attendu : `review.sqlite` et `review.html` sont créés ; la page s’ouvre.

Les aperçus sont facultatifs et vérifiés par leur manifeste.
La page privée peut contenir des photos, textes et descriptions. Ne l’hébergez pas publiquement.
Les candidats viennent des mots d’objets, pas des descriptions ou de l’OCR.
Des thèmes sensibles restent au choix manuel. Un objet sans candidat est possible.
Exemple fictif : `planeur` peut proposer Getty AAT `300211102`, `gliders (aircraft)`.
La [définition du concept](../ontology/GETTY-SELECTION.md) aide à distinguer les homonymes.

## Choisir pour chaque objet

1. Examinez l’aperçu privé.

   Résultat attendu : vous pouvez comparer la proposition à l’image.

2. Lisez les définitions des candidats.

   Résultat attendu : leur sens est clair avant sélection.

3. Sélectionnez les concepts pertinents, avec la recherche manuelle si nécessaire.

   Résultat attendu : seuls les choix voulus sont cochés.

4. Choisissez « Valider ces mots-clés / Confirm these keywords » ou « Rejeter la proposition / Reject the suggestion ».

   Résultat attendu : une décision en attente apparaît pour cet objet.

Vous pouvez laisser une proposition sans décision.
Changer la sélection ou la note annule la confirmation en attente ; il faut confirmer à nouveau.
Ces choix ne valident pas les phrases complètes, les identités ou les coordonnées.

## Enregistrer les décisions

1. Choisissez « Exporter mes décisions / Export my decisions ».

   Résultat attendu : le navigateur télécharge un fichier JSON de brouillon.

2. Importez ce fichier avec son chemin réel.

   ```powershell
   & .\scripts\Import-KeywordDecisions.ps1 -SessionDirectory 'D:\EtatPrive\revue-001' -DecisionsFile 'C:\Telechargements\gnu-apmg-decisions-EXEMPLE-r0.json' -Actor 'moi'
   ```

   Résultat attendu : le script indique le nombre de décisions et une nouvelle révision.

3. Fermez l’ancien onglet.

   Résultat attendu : la page périmée n’est plus utilisée.

4. Rouvrez `review.html`.

   Résultat attendu : la nouvelle révision est visible.

L’acteur est un nom déclaré, pas une identité authentifiée.
L’import rejette entièrement un lot incohérent ou provenant d’une ancienne révision différente.
Le même lot avec le même acteur est reconnu sans doubler les événements.
La base conserve l’historique ; les observations source restent inchangées.
Cet historique ne résiste pas à toute modification directe de SQLite.

## Dépanner et poursuivre

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| Choix absents après réouverture | Importez le fichier exporté. | La révision de session augmente. |
| Ancienne révision refusée | Repartez de la page actuelle. | Le nouveau brouillon vise la bonne révision. |
| Page non régénérée après import réussi | Exécutez la commande de rendu ci-dessous. | La page reprend les décisions enregistrées. |

```powershell
& .\.venv-phase2\Scripts\python.exe -m photosemantique.review render 'D:\EtatPrive\revue-001'
& .\.venv-phase2\Scripts\python.exe -m photosemantique.review status 'D:\EtatPrive\revue-001'
```

Un changement de vocabulaire exige une nouvelle session ; aucune migration automatique n’est disponible.
La revue a des tests synthétiques et des interactions simulées, sans validation visuelle complète.
Poursuivez avec l’[export XMP sur copies](export-xmp.md). Les références d’[évaluation](evaluation-recherche.md) restent séparées.
