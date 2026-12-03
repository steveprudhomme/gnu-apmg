# Installer et préparer GNU APMG

[English](INSTALL.en.md)

**Version : 0.4.0a1.** Ce guide utilise Windows 11 et PowerShell.
Python 3.12 ou plus récent est requis. ExifTool lit les métadonnées, les informations enregistrées avec une photo.
Les chemins ci-dessous sont fictifs. Adaptez-les avant exécution, depuis la racine du projet.

## Vérifier le noyau depuis les sources

1. Vérifiez la version de Python.

   ```powershell
   py --version
   ```

   Résultat attendu : Python 3.12 ou plus récent.

2. Vérifiez la version du projet.

   ```powershell
   py -m photosemantique --version
   ```

   Résultat attendu : `GNU APMG 0.4.0a1`.

3. Installez ExifTool selon le [guide officiel ExifTool](https://exiftool.org/).

   Résultat attendu : un exécutable local et son dossier `exiftool_files` restent ensemble.

4. Vérifiez cet exécutable.

   ```powershell
   & 'C:\Outils\ExifTool\exiftool.exe' -ver
   ```

   Résultat attendu : un numéro de version. La version du pilote enregistré était 13.63.

## Faire un premier inventaire

Les photos sont dans `C:\Photos\Pilote`. Les sorties sont dans `C:\PhotoSemantique-Etat`, hors des photos et de Git.
SQLite est le format de la base locale. JSONL contient un enregistrement JSON par ligne.

1. Lancez l’inventaire.

   ```powershell
   py -m photosemantique scan 'C:\Photos\Pilote' --db 'C:\PhotoSemantique-Etat\inventaire.sqlite' --jsonl 'C:\PhotoSemantique-Etat\inventaire.jsonl' --exiftool 'C:\Outils\ExifTool\exiftool.exe'
   ```

   Résultat attendu : la base et le fichier JSONL privés sont créés ; les photos restent inchangées.

2. Affichez le bilan.

   ```powershell
   py -m photosemantique report --db 'C:\PhotoSemantique-Etat\inventaire.sqlite'
   ```

   Résultat attendu : des nombres agrégés, sans chemins privés.

L’option `--no-exif` remplace `--exiftool` pour un essai sans extraction de métadonnées.
Un tel essai ne valide pas la lecture ExifTool.

## Installation de développement facultative

Un environnement virtuel isole les paquets Python du projet.
L’installation peut télécharger les outils de construction définis dans `pyproject.toml`.
Le lancement depuis les sources reste possible sans cette installation.

1. Créez l’environnement.

   ```powershell
   py -m venv .venv
   ```

   Résultat attendu : le dossier `.venv` existe.

2. Installez le projet dans cet environnement.

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -e .
   ```

   Résultat attendu : l’installation se termine sans erreur.

3. Vérifiez la commande installée.

   ```powershell
   .\.venv\Scripts\gnu-apmg.exe --version
   ```

   Résultat attendu : `GNU APMG 0.4.0a1`. L’alias `photosemantique` reste disponible après installation.

## Ajouter les fonctions expérimentales

La Phase 2 prépare les images et produit des propositions de vision ou de texte.
La reconnaissance optique de caractères (OCR) propose une transcription ; elle ne confirme pas son exactitude.

1. Vérifiez l’espace libre avant les téléchargements de plusieurs Go.

   Résultat attendu : assez d’espace pour les paquets, modèles et sorties privées.

2. Exécutez la préparation optionnelle.

   ```powershell
   & .\scripts\Setup-Phase2.ps1 -DownloadVisionModel -DownloadOcrModels
   ```

   Résultat attendu : `.venv-phase2` et les modèles locaux sont disponibles.

Les versions déclarées sont dans `pyproject.toml` et `requirements-phase2-windows.lock.txt`.
Ce verrouillage Windows ne prouve aucune compatibilité sur tous les systèmes.
Ne supprimez pas la cible d’une éventuelle jonction `.venv-phase2` comme un simple cache.

## Vérifier ou poursuivre

- [Tutoriel d’inventaire](docs/tutorial/phase-1.md) : empreintes avant et après.
- [Tutoriel Phase 2](docs/tutorial/phase-2.md) : préparation et modèles.
- [Revue des mots-clés](docs/tutorial/revue-mots-cles.md) : export puis import des décisions.
- [Export XMP sur copies](docs/tutorial/export-xmp.md) : plan et annulation.
- [Évaluation et recherche](docs/tutorial/evaluation-recherche.md) : environnement Phase 2 et SQLite FTS5, son moteur de recherche textuelle.
- [Laboratoire digiKam](docs/tutorial/digikam-lab.md) : installation séparée et test visuel encore attendu.
- [Dépannage par symptôme](docs/manual/troubleshooting.md).

Le [bilan de révision](docs/redaction/audit.md) donne les derniers résultats des tests et les limites restantes.
Le paquet de développement a été construit hors ligne ; aucune installation globale ni version binaire signée n’est revendiquée.

## Préparer la publication des manuels

La publication utilise Python 3.12 ou plus, DITA-OT 4.4.2, Java 17 ou plus et GNU Texinfo.
Apache FOP produit les PDF ; la transformation HTML5 produit les pages Web.
`makeinfo` ou `texi2any --info` compile les sources Texinfo.
Les lecteurs GNU Info et man servent aux contrôles de lecture ; groff compose les pages man.
Sous Windows, le parcours prévu utilise Ubuntu dans WSL pour Java, DITA-OT et Texinfo.
Les outils locaux et leur configuration JSON restent hors Git.
Aucun outil LaTeX n’est nécessaire.

```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1'
```

Résultat attendu : `fr-CA/{pdf,html5,man,info}` et `en-CA/{pdf,html5,man,info}` sous le dossier demandé.
Le nom historique du script est conservé ; il publie les quatre formats.
Le [tutoriel de publication](docs/redaction/review-tutorial.md) décrit les sources, les contrôles et les limites.
