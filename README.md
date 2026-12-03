# GNU APMG — Décrire vos photos localement

[Read this page in English](README.en.md)

GNU APMG inventorie vos photos et propose des métadonnées, les informations qui les décrivent, sur votre ordinateur.
Vous choisissez les mots-clés avant leur export sur des copies.

**Gratuit, libre et open source**, sous [GNU GPL version 3 uniquement](COPYING), sans garantie.
**Préalpha 0.4.0a1** : logiciel expérimental, à cadence irrégulière, sans date de prochaine version promise.
Le nom complet est GNU Automatic Picture Metadata generator ; aucun rattachement officiel à GNU n’est revendiqué.

## Comprendre le périmètre

Le parcours actuel couvre l’inventaire, les propositions locales, la revue humaine et l’export sur de nouvelles copies.
L’inventaire ne modifie pas les photos originales ; l’export crée des compagnons XMP, des fichiers d’annotations près des copies.
Les fonctions prévues sont indiquées plus bas ; elles ne sont pas disponibles aujourd’hui.

## Voir un exemple de commande

Depuis le dossier du dépôt, exécutez cette commande PowerShell :

```powershell
py -m photosemantique --version
```

Sortie exacte pour cette version :

```console
GNU APMG 0.4.0a1
```

![Les photos sont lues ; un inventaire local est écrit dans un dossier séparé.](docs/images/phase1-pipeline.svg)

Le schéma montre le parcours d’inventaire. Il ne représente pas une capture d’interface.

## Repérer les fonctions disponibles et prévues

**Disponibles**

- Inventaire et détection des copies exactes par SHA-256, une empreinte calculée sur le contenu du fichier.
- Lecture des métadonnées intégrées avec ExifTool, un outil facultatif.
- Préparation d’images HEIC et propositions expérimentales de vision avec les dépendances facultatives. HEIC est un format d’image.
- Reconnaissance optique de caractères (OCR), qui propose le texte présent dans une image, avec les dépendances facultatives.
- Revue humaine des mots-clés et export de compagnons XMP sur des copies.
- Préparation de références humaines, des réponses vérifiées pour mesurer les erreurs, et recherche locale par mots.

**Prévues, non implémentées**

- Géocodage, pour retrouver un lieu, et reconnaissance faciale.
- Recherche vectorielle, par proximité de représentations numériques, et graphe d’événements, pour relier des événements.

## Vérifier les prérequis

- **Python 3.12 ou plus récent** est requis. Le module Python conserve le nom `photosemantique`.
- **Windows 11 avec PowerShell** est le parcours vérifié. Linux figure dans les contrôles automatisés du dépôt.
- Le parcours HEIC complet n’est pas garanti sur Linux.
- Le noyau d’inventaire ne demande aucun paquet Python supplémentaire. ExifTool ajoute la lecture des métadonnées intégrées.
- Les fonctions expérimentales demandent des dépendances facultatives et des modèles locaux, des fichiers utilisés pour produire les propositions.
- Le minimum de processeur, de mémoire et d’espace disque n’est pas établi. Les modèles peuvent demander plusieurs Go.

Le [guide d’installation](INSTALL.md) précise les outils, les modèles et les dépendances de chaque fonction.

## Démarrer sans installation

Ouvrez PowerShell dans le dossier du dépôt contenant ce README.
Ces vérifications ne lisent aucune photo et ne créent aucune sortie privée.

1. Vérifiez la version de Python.

   ```powershell
   py --version
   ```

   Résultat attendu : Python 3.12 ou plus récent.

2. Affichez l’aide du projet.

   ```powershell
   py -m photosemantique --help
   ```

   Résultat attendu : les commandes `scan` et `report` apparaissent.

Le [tutoriel d’inventaire](docs/tutorial/phase-1.md) poursuit avec vos copies de photos.
Gardez les sorties privées hors des dossiers de photos et du dépôt Git, l’historique des fichiers du projet.

## Connaître le statut et les limites

- La préalpha **0.4.0a1** évolue à cadence irrégulière. Aucune date de livraison ni version binaire signée n’est promise.
- Les propositions automatiques peuvent être fausses. Les décisions de mots-clés restent distinctes des références servant à mesurer les erreurs.
- Aucune référence humaine d’évaluation n’est remplie ; les mesures de qualité restent indéfinies (`null`).
- Le test dans l’interface graphique digiKam et l’aller-retour des annotations restent à réaliser.
- Comprendre ce README en **30 secondes** est un objectif non mesuré.
- Aucune conformité WCAG, ASD-STE100, ISO ou PDF/UA n’est revendiquée ; les tests automatiques ne suffisent pas.

Le [bilan de révision](docs/redaction/audit.md) détaille les contrôles réalisés, les résultats pilotes et les essais restants.

## Lire les manuels et participer

- [Télécharger les manuels 0.4.0a1 en PDF, HTML5, man et Info](output/manual/gnu-apmg-manuals-0.4.0a1.zip).
- [Lire le PDF français](output/pdf/gnu-apmg-manual-fr.pdf) ou [le PDF anglais](output/pdf/gnu-apmg-manual-en.pdf).
- [Choisir une tâche dans le manuel](docs/manual/README.md) ou [résoudre un problème par symptôme](docs/manual/troubleshooting.md).
- [Reconstruire les quatre formats sans LaTeX](docs/redaction/review-tutorial.md) depuis les sources DITA, un format de documentation par sujets.
- [Contribuer au projet](CONTRIBUTING.md) et [lire le code de conduite](CODE_OF_CONDUCT.md).
- [Consulter les changements](CHANGELOG.md), [les travaux prévus](ROADMAP.md) et [les questions fréquentes](FAQ.md).
- [Signaler un problème sur GitHub Issues](https://github.com/steveprudhomme/gnu-apmg/issues).
- [Protéger les données privées](PRIVACY.md) et [comprendre la gouvernance](GOVERNANCE.md).
- [Consulter les licences des vocabulaires](third_party/vocabularies/README.md) et [le dépôt public](https://github.com/steveprudhomme/gnu-apmg).

L’archive et les PDF publiés sont dans ce dépôt. Les photos et les sorties privées restent hors Git.
