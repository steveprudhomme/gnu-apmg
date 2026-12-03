# GNU Automatic Picture Metadata generator (GNU APMG)

[Read this page in English](README.en.md)

GNU APMG inventorie vos photos et propose des métadonnées, les informations qui les décrivent, sur votre ordinateur.
Vous choisissez les mots-clés ; les propositions automatiques ne garantissent pas leur exactitude et les photos originales restent inchangées.

**Gratuit, libre et open source**, sous [GNU GPL version 3 uniquement](COPYING), sans garantie.
**Préalpha 0.3.0a3** : logiciel expérimental, sans cadence de publication promise ni rattachement officiel à GNU.

![Les photos sont lues ; un inventaire local est écrit dans un dossier séparé.](docs/images/phase1-pipeline.svg)

Ce schéma illustre le parcours d’inventaire ; ce n’est pas une capture d’interface. Aucune vidéo de démonstration n’est disponible.

## Préparer le premier essai

- **Python 3.12 ou plus récent** est requis. Le module Python conserve le nom `photosemantique`.
- **Windows** est le système vérifié. Linux figure dans les contrôles automatisés du dépôt, sans garantie du parcours HEIC complet.
- HEIC est un format d’image. Sa préparation utilise les bibliothèques facultatives Pillow et pillow-heif.
- Le noyau d’inventaire ne demande aucun paquet Python supplémentaire. ExifTool ajoute la lecture des métadonnées intégrées.
- La vision propose des descriptions et des objets. Elle utilise Ollama, un outil qui exécute un modèle d’intelligence artificielle local.
- Le poste pilote de vision possède une NVIDIA RTX 4070 de **12 Go**. Ollama et cette carte servent à la vision ; le noyau n’en dépend pas.
- La reconnaissance optique de caractères (OCR) propose le texte présent dans une image ; elle utilise les paquets facultatifs PaddleOCR et PaddlePaddle.

Le [guide d’installation](INSTALL.md) détaille les dépendances facultatives, les modèles et leurs téléchargements de plusieurs Go.

## Vérifier le démarrage sans installation

Ces commandes PowerShell s’exécutent depuis le dossier du dépôt, où se trouve ce README.
Elles ne créent aucune sortie privée et n’installent rien sur votre ordinateur.

1. Vérifiez la version de Python.

   ```powershell
   py --version
   ```

   Résultat attendu : Python 3.12 ou plus récent.

2. Vérifiez la version de GNU APMG.

   ```powershell
   py -m photosemantique --version
   ```

   Résultat attendu : `GNU APMG 0.3.0a3`.

3. Affichez l’aide.

   ```powershell
   py -m photosemantique --help
   ```

   Résultat attendu : les commandes `scan` et `report` apparaissent.

Le [tutoriel d’inventaire](docs/tutorial/phase-1.md) poursuit avec vos copies de photos.
Toutes les sorties privées doivent rester hors des dossiers de photos et du dépôt Git, l’historique public du projet.

## Distinguer les fonctions disponibles et prévues

| État | Fonction |
| --- | --- |
| Disponible | Inventaire et détection des copies exactes par SHA-256, une empreinte calculée sur le contenu du fichier. |
| Disponible avec ExifTool | Lecture des métadonnées intégrées. L’option `--no-exif` permet un essai sans cette lecture. |
| Expérimental, disponible avec dépendances facultatives | Préparation HEIC, propositions de vision et OCR. |
| Disponible | Revue humaine des mots-clés et export de compagnons XMP, fichiers d’annotations placés près de nouvelles copies. |
| Disponible | Préparation de références humaines, réponses vérifiées pour mesurer les erreurs, et recherche locale par mots. |
| Prévu, non implémenté | Géocodage, c’est-à-dire retrouver un lieu, et reconnaissance faciale. |
| Prévu, non implémenté | Recherche vectorielle, par proximité de représentations numériques, et graphe d’événements, reliant des événements. |

## Comprendre les résultats et les limites

- Le pilote de Phase 1 a inventorié **200 copies : 100 HEIC, 50 JPG et 50 PNG**, sans empreinte modifiée.
- L’évaluation actuelle contient **54 observations sur 3 photos privées**, issues de cinq fichiers d’analyse.
- **Zéro référence humaine d’évaluation** est remplie ; les mesures de qualité restent indéfinies (`null`).
- Les décisions de mots-clés forment une revue distincte ; elles ne remplacent pas les références d’évaluation.
- La vision a accepté deux essais HEIC sur trois et refusé une réponse incomplète ; cela ne prouve aucune précision générale.
- Le README vise une compréhension en **30 secondes**. Aucun essai chronométré avec un lecteur n’a été réalisé.
- L’export XMP concerne seulement de nouvelles copies. Les copies gardent leurs métadonnées intégrées et restent privées.
- Le test dans l’interface graphique digiKam et l’aller-retour des annotations restent en attente.
- Aucune version binaire signée n’est disponible. Les objectifs de lisibilité et d’accessibilité ne constituent pas des validations réalisées.

Le [bilan de révision](docs/redaction/audit.md) donne les résultats des contrôles et les vérifications restantes.

## Découvrir la suite et participer

- [Installer GNU APMG](INSTALL.md) et [choisir une tâche dans le manuel](docs/manual/README.md).
- [Lire les sources DITA du manuel](docs/dita/README.md), un format de documentation organisé par sujets.
- [Manuel PDF français](output/pdf/gnu-apmg-manual-fr.pdf) et [manuel PDF anglais](output/pdf/gnu-apmg-manual-en.pdf).
- Ces PDF sont produits depuis DITA avec LaTeX/XeLaTeX, des outils de composition. Les pages rendues et les commandes ont été vérifiées. La certification PDF/UA reste ouverte.
- [Résoudre un problème](docs/manual/troubleshooting.md) et [consulter les questions fréquentes](FAQ.md).
- [Contribuer au projet](CONTRIBUTING.md) et [lire le code de conduite](CODE_OF_CONDUCT.md).
- [Consulter les changements](CHANGELOG.md) et [les travaux prévus](ROADMAP.md).
- [Signaler un problème sur GitHub Issues](https://github.com/steveprudhomme/gnu-apmg/issues).
- [Comprendre la gouvernance](GOVERNANCE.md) et [protéger les données privées](PRIVACY.md).
- [Consulter les licences propres aux vocabulaires](third_party/vocabularies/README.md) et [le dépôt public GNU APMG](https://github.com/steveprudhomme/gnu-apmg).
