# Inventorier des photos sans les modifier

[English](phase-1.en.md)

Ce tutoriel utilise GNU APMG 0.3.0a3 sous PowerShell, depuis la racine du projet.
L’inventaire décrit les fichiers ; il ne réorganise pas les photos.
ExifTool lit leurs métadonnées, les informations enregistrées avec une image.

Prérequis : [installation préparée](../../INSTALL.md), copies privées et sauvegarde indépendante.
Les chemins d’exemple sont fictifs. Les sorties restent hors des photos et de Git.

![Les photos sont lues et la base est écrite dans un autre dossier.](../images/phase1-pipeline.svg)

## Préparer les dossiers

1. Placez vos copies dans `C:\Photos\Pilote`.

   Résultat attendu : seules les photos choisies sont dans ce dossier.

2. Créez le dossier privé `C:\PhotoSemantique-Etat`.

   Résultat attendu : il est séparé des photos et du dépôt.

3. Relevez les empreintes initiales avec PowerShell.

   ```powershell
   Get-ChildItem -LiteralPath 'C:\Photos\Pilote' -File -Recurse |
     Get-FileHash -Algorithm SHA256 |
     Sort-Object Path |
     Select-Object Path, Hash |
     ConvertTo-Json -Depth 4 |
     Set-Content -LiteralPath 'C:\PhotoSemantique-Etat\avant.json' -Encoding utf8
   ```

   Résultat attendu : `avant.json` contient les empreintes privées des fichiers.

SHA-256 calcule une empreinte du contenu. Deux empreintes identiques servent ici à détecter des copies exactes.
Les relevés avant et après supposent un ensemble de fichiers stable.

## Lancer l’inventaire

1. Exécutez le scan avec votre ExifTool local.

   ```powershell
   py -m photosemantique scan 'C:\Photos\Pilote' --db 'C:\PhotoSemantique-Etat\inventaire.sqlite' --jsonl 'C:\PhotoSemantique-Etat\inventaire.jsonl' --exiftool 'C:\Outils\ExifTool\exiftool.exe'
   ```

   Résultat attendu : une base SQLite et un manifeste JSONL privés sont disponibles.

2. Affichez le rapport.

   ```powershell
   py -m photosemantique report --db 'C:\PhotoSemantique-Etat\inventaire.sqlite'
   ```

   Résultat attendu : le rapport donne les nombres de contenus, chemins, scans et erreurs.

SQLite est une base locale. JSONL stocke un enregistrement JSON par ligne.
Le code de sortie vaut `0` sans erreur, `2` pour un résultat partiel et `1` pour une erreur fatale.
L’option `--no-exif` permet un essai sans métadonnées ; elle ne valide pas ExifTool.
Les liens symboliques et jonctions rencontrés pendant le parcours sont ignorés.
Une extension connue ne garantit pas qu’un fichier est une image valide.

## Contrôler les fichiers

1. Relevez les empreintes finales.

   ```powershell
   Get-ChildItem -LiteralPath 'C:\Photos\Pilote' -File -Recurse |
     Get-FileHash -Algorithm SHA256 |
     Sort-Object Path |
     Select-Object Path, Hash |
     ConvertTo-Json -Depth 4 |
     Set-Content -LiteralPath 'C:\PhotoSemantique-Etat\apres.json' -Encoding utf8
   ```

   Résultat attendu : `apres.json` décrit le même ensemble de fichiers.

2. Comparez les relevés.

   ```powershell
   Compare-Object (Get-Content -LiteralPath 'C:\PhotoSemantique-Etat\avant.json') (Get-Content -LiteralPath 'C:\PhotoSemantique-Etat\apres.json')
   ```

   Résultat attendu : aucune différence affichée.

Cette comparaison ne détecte pas une modification exactement annulée entre les deux relevés.
La base ne remplace pas une sauvegarde des photos.

## Comprendre le bilan

![Les contenus, emplacements, scans et métadonnées sont conservés séparément.](../images/phase1-database.svg)

Un exemple synthétique enregistré contient trois fichiers, deux contenus et un groupe de copies exactes.
Ces nombres ne sont pas le résultat attendu pour toutes les collections.
Le pilote réel enregistré utilisait 200 copies : 100 HEIC, 50 JPG et 50 PNG.
Deux scans avec ExifTool 13.63 ont terminé sans erreur et sans empreinte modifiée.
Les formats non représentés et tous les HEIC possibles ne sont pas validés par cet essai.

## Dépanner

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| ExifTool introuvable | Vérifiez le chemin de `--exiftool`. | La commande `-ver` affiche sa version. |
| Sortie refusée | Choisissez un dossier hors des photos et de Git. | Le scan accepte le nouvel emplacement. |
| Code de sortie `2` | Examinez les erreurs privées de `scan_items`. | Chaque fichier en échec a une cause identifiée. |
| Scan interrompu | Relancez la même commande. | Un nouveau scan apparaît sans doubler les contenus. |

Une interruption capturable devient `interrupted`. Une coupure brutale peut laisser `running` ; la récupération complète reste à améliorer.
Consultez le [pilote privé](../validation/pilot-runbook.md), le [dépannage](../manual/troubleshooting.md) et la [Phase 2](phase-2.md).
Les anciens bilans de tests sont conservés dans l’historique Git et la [feuille de route](../../ROADMAP.md).
