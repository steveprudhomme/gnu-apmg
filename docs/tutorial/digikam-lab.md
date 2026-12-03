# Tester digiKam dans un laboratoire privé

[English](digikam-lab.en.md)

Le laboratoire est un dossier d’essai contenant de nouvelles copies HEIC et leurs compagnons XMP.
Un compagnon XMP stocke les métadonnées à côté de l’image.
L’affichage et l’aller-retour digiKam restent à réaliser. Une comparaison initiale a seulement vérifié les copies.

Prérequis : [export XMP disponible](export-xmp.md), environnement Phase 2 et digiKam installé séparément.
La préparation enregistrée utilise digiKam 9.1.0 Qt6 Windows 64 bits, hors du dépôt.
Son empreinte a été comparée à celle de KDE ; sa signature détachée n’a pas été vérifiée cryptographiquement.
Les chemins ci-dessous sont fictifs. Exécutez les commandes depuis la racine avec PowerShell.

![Le lot de référence reste séparé du laboratoire, de sa base et de sa configuration.](../images/digikam-lab.svg)

## Préparer un nouvel essai

1. Fermez digiKam.

   Résultat attendu : aucune instance ne peut réutiliser une autre collection.

2. Préparez le laboratoire.

   ```powershell
   & .\scripts\Invoke-DigiKamLab.ps1 -Action Prepare -ReferenceExport 'D:\EtatPrive\export-xmp-001' -LabDirectory 'D:\EtatPrive\digikam-001'
   ```

   Résultat attendu : `collection`, `config`, `database`, `baseline.json` et `observations.json` sont disponibles.

3. Ouvrez ce laboratoire avec votre exécutable local.

   ```powershell
   & .\scripts\Invoke-DigiKamLab.ps1 -Action Open -LabDirectory 'D:\EtatPrive\digikam-001' -DigiKam 'C:\Outils\digiKam\digikam.exe'
   ```

   Résultat attendu : le lanceur indique les chemins de collection et de base dédiés.

Le dossier doit être nouveau, hors Git et du lot de référence.
Les copies gardent leurs métadonnées privées.
Une base et une configuration dédiées n’isolent pas nécessairement tous les caches de digiKam.

## Vérifier la lecture

1. Choisissez uniquement `D:\EtatPrive\digikam-001\collection` dans l’assistant.

   Résultat attendu : aucune photothèque personnelle n’est ajoutée.

2. Choisissez SQLite dans `D:\EtatPrive\digikam-001\database`.

   Résultat attendu : le chemin correspond à celui du lanceur.

3. Activez la lecture des compagnons avec la convention `image.ext.xmp`.

   Résultat attendu : le réglage conserve l’extension de l’image dans le nom du compagnon.

4. Examinez les aperçus et les étiquettes.

   Résultat attendu : les concepts du plan sont visibles ; le lot enregistré attend 4 concepts et 3 concepts.

5. Consignez chaque observation dans `observations.json`.

   Résultat attendu : `pass`, `fail` ou `not_visible` remplace `not_tested` pour les points examinés.

Les libellés des réglages dépendent de la langue de digiKam.
L’absence d’un panneau montrant les identifiants ne prouve pas leur perte.
N’activez ni géocodage ni reconnaissance faciale pour cet essai.

## Vérifier l’aller-retour

1. Réglez l’écriture uniquement dans les compagnons XMP.

   Résultat attendu : aucune écriture intégrée dans les images n’est sélectionnée.

2. Désactivez la synchronisation différée.

   Résultat attendu : l’écriture de l’essai peut être observée directement.

3. Lancez la synchronisation base vers fichiers uniquement sur cette collection.

   Résultat attendu : les deux copies du laboratoire sont les seules images ciblées.

4. Fermez digiKam après la fin du traitement.

   Résultat attendu : aucun traitement n’est encore actif pendant la comparaison.

5. Comparez les fichiers.

   ```powershell
   & .\scripts\Invoke-DigiKamLab.ps1 -Action Compare -LabDirectory 'D:\EtatPrive\digikam-001'
   ```

   Résultat attendu : `comparison.json` distingue référence, images, octets XMP et propriétés XML.

La comparaison ne prouve pas une écriture si les fichiers sont restés inchangés.
Elle ignore certains changements d’ordre et de préfixes XML ; elle ne calcule pas toute équivalence possible.
Un ancien rapport ne vaut pas résultat pour une nouvelle tentative refusée.

## Dépanner

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| Autre instance détectée | Fermez l’instance existante. | Le lanceur accepte le démarrage dédié. |
| Étiquettes absentes | Vérifiez la lecture des compagnons sur la collection d’essai. | Les réglages utilisent `image.ext.xmp`. |
| Propriétés perdues | Conservez le laboratoire pour diagnostic. | Le rapport permet une comparaison précise. |
| Nouvel essai nécessaire | Préparez un autre dossier neuf. | La référence reste intacte. |

N’appliquez pas l’annulation de l’export au laboratoire : son journal appartient au lot de référence.
Consultez les [réglages officiels de métadonnées digiKam](https://docs.digikam.org/en/setup_application/metadata_settings.html).
