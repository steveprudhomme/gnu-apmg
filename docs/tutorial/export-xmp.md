# Exporter les mots-clés sur des copies

[English](export-xmp.en.md)

Un compagnon XMP est un fichier de métadonnées placé à côté d’une image.
L’export utilise les dernières décisions acceptées ou corrigées de la [revue](revue-mots-cles.md).
Les rejets et les absences de décision n’ajoutent rien.
Prérequis : environnement Phase 2, session relue et photos correspondantes disponibles.
PowerShell est ouvert à la racine du projet. Les chemins sont fictifs.

![Un plan précède la création des copies et des compagnons ; le journal permet l’annulation.](../images/xmp-export.svg)

## Préparer le plan

1. Exécutez la simulation.

   ```powershell
   & .\scripts\Export-ValidatedKeywords.ps1 -SessionDirectory 'D:\EtatPrive\revue-001' -ImagesDirectory 'D:\Photos\Pilote' -Output 'D:\EtatPrive\plan-xmp.json' -PlanOnly
   ```

   Résultat attendu : un plan privé décrit les photos retrouvées et les concepts retenus.

2. Examinez les erreurs et les concepts du plan.

   Résultat attendu : chaque contenu nécessaire est retrouvé par SHA-256, son empreinte de fichier.

Un nom seul ne prouve pas l’identité d’une photo. Un contenu manquant empêche l’export.
La simulation ne crée aucune copie ni aucun compagnon.

## Créer le lot

1. Lancez l’export vers un dossier nouveau.

   ```powershell
   & .\scripts\Export-ValidatedKeywords.ps1 -SessionDirectory 'D:\EtatPrive\revue-001' -ImagesDirectory 'D:\Photos\Pilote' -Output 'D:\EtatPrive\export-xmp-001'
   ```

   Résultat attendu : `files`, `backups` si nécessaire et `journal.json` apparaissent dans le lot.

2. Comparez le bilan au plan.

   Résultat attendu : les photos et les concepts exportés correspondent à votre choix.

Le lot doit être hors des images, de la session et de Git.
Les fichiers suivent la convention `image.ext.xmp`.
Les copies conservent leurs métadonnées intégrées : elles ne sont pas anonymisées.
Les décisions et les originaux restent inchangés.

## Comprendre les champs

| Champ | Contenu |
| --- | --- |
| `dc:subject` | Libellés sans doublons exacts |
| `lr:hierarchicalSubject` | Chemins de classement connus ; extension Adobe |
| `Iptc4xmpExt:AboutCvTerm` | Identifiants et noms des concepts |

Les Media Topics ne sont pas des codes IPTC SubjectCode.
Un fragment Getty ne fournit pas toujours tous les parents ; aucune hiérarchie complète n’est inventée.
Les notes, acteurs, descriptions, textes OCR, noms et coordonnées ne sont pas ajoutés.

Un compagnon existant est fusionné avec prudence et sauvegardé.
Deux conventions présentes ensemble, un XML ambigu ou un encodage non pris en charge provoquent un refus.
Le format accepté est UTF-8, avec ou sans marque initiale. UTF-16 n’est pas converti automatiquement.
Les propriétés inconnues sont préservées selon leur sens ; les octets initiaux restent dans la sauvegarde.

## Vérifier et annuler si nécessaire

ExifTool a relu deux copies HEIC dans l’essai enregistré : 4 concepts pour une photo, 3 pour l’autre.
L’affichage et l’aller-retour digiKam restent à vérifier dans un [laboratoire séparé](digikam-lab.md).
Une relecture de fichier ne prouve pas la compatibilité de tous les logiciels.

1. Exécutez l’annulation seulement si vous souhaitez retirer cet export.

   ```powershell
   & .\scripts\Undo-KeywordExport.ps1 -ExportDirectory 'D:\EtatPrive\export-xmp-001'
   ```

   Résultat attendu : les nouveaux compagnons sont retirés ou les anciens sont restaurés dans le lot.

Les copies de photos restent présentes. L’annulation ne touche ni les sources ni leurs compagnons.
Une empreinte modifiée provoque un refus. L’état `rolling_back` permet de reprendre une annulation interrompue.
Le journal n’est pas une preuve cryptographique inviolable.

## Dépanner

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| Source manquante | Vérifiez le dossier d’images utilisé par le plan. | Chaque empreinte nécessaire est retrouvée. |
| Deux compagnons détectés | Examinez les deux conventions sur une copie de travail. | Le conflit est compris avant une nouvelle tentative. |
| Annulation refusée | Comparez les fichiers au journal privé. | La modification externe est identifiée. |
| Mots-clés invisibles dans digiKam | Suivez le protocole du laboratoire. | La lecture des compagnons est testée séparément. |

Les essais d’annulation utilisent des données fictives. Aucun lot privé n’est annulé pour vous par ce guide.
