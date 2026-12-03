# Relancer un pilote privé

[English](pilot-runbook.en.md)

Prérequis : [installation prête](../../INSTALL.md), copies privées, espace libre et sauvegarde indépendante.
Un premier pilote de 200 copies est enregistré ; cette réussite n’autorise pas automatiquement un nouvel essai sur tous les originaux.

1. Choisissez le dossier de copies à analyser.

   Résultat attendu : le corpus contient entre 100 et 200 fichiers choisis selon le [protocole](pilot-protocol.md).

2. Choisissez un dossier de sortie hors des photos et de Git.

   Résultat attendu : base, manifeste et relevés ne peuvent pas entrer dans le dépôt public.

3. Vérifiez ExifTool avec le script de tests synthétiques.

   ```powershell
   & .\scripts\Test-ExifTool.ps1
   ```

   Résultat attendu : le test réel ExifTool réussit ; les éventuels tests ignorés sont identifiés.

4. Relevez les empreintes initiales selon le [tutoriel d’inventaire](../tutorial/phase-1.md).

   Résultat attendu : chaque fichier attendu possède un relevé privé.

5. Exécutez le scan avec le chemin ExifTool explicite.

   Résultat attendu : le code de sortie est `0` ; tout code `2` impose une revue des erreurs.

6. Consultez le rapport avec la commande `report` du tutoriel.

   Résultat attendu : les nombres correspondent à la liste indépendante.

7. Comparez les empreintes finales au relevé initial.

   Résultat attendu : aucune différence inexpliquée.

8. Rédigez un bilan agrégé sans identifiants privés.

   Résultat attendu : seuls nombres, versions, erreurs résumées et limites peuvent être partagés.

Les fichiers admissibles suivent les extensions de `photosemantique/inventory.py`.
Une base SQLite ne sauvegarde pas les photographies.
Le manque d’espace, une modification source ou une erreur d’accès systématique imposent un arrêt pour diagnostic.
Le logiciel de synchronisation du dossier peut transférer des fichiers indépendamment de GNU APMG.

![Les copies du pilote sont contrôlées avant et après les scans.](../images/exiftool-validation.svg)

L’essai enregistré contient 100 HEIC, 50 JPG et 50 PNG, avec ExifTool 13.63.
Les empreintes sont restées inchangées. Les bases, chemins, copies et journaux restent privés.
La [Phase 2](../tutorial/phase-2.md) et l’[export](../tutorial/export-xmp.md) ont leurs propres conditions.
