# Questions fréquentes

[English](FAQ.en.md)

## Les résultats sont-ils confirmés ?

Non. Les analyses restent des propositions, avec leur source et leur statut `suggested`.
La revue des mots-clés conserve vos décisions séparément. Elle ne confirme pas les descriptions complètes.

## Les photos quittent-elles mon ordinateur ?

L’analyse utilise des outils locaux. L’installation peut télécharger des paquets et des modèles.
Un dossier synchronisé peut aussi déclencher des transferts par son propre logiciel.
Les sorties contiennent des informations privées : gardez-les hors de Git.
Consultez la [politique de confidentialité](PRIVACY.md).

## Les HEIC fonctionnent-ils ?

Le pilote a lu les métadonnées de 100 copies HEIC sans changer leurs empreintes.
Dix HEIC ont produit des images de travail réduites. Trois ont servi aux essais de vision et de texte.
Ces essais ne couvrent pas tous les HEIC, les couleurs HDR ou l’affichage digiKam.
Le [tutoriel Phase 2](docs/tutorial/phase-2.md) explique ces limites.

## Une carte graphique de 12 Go suffit-elle ?

Ce n’est pas garanti. Deux essais privés de vision ont abouti ; un troisième a produit une réponse incomplète.
La reconnaissance optique de caractères (OCR) utilise le processeur dans les essais enregistrés.
Consultez le [budget mémoire](docs/architecture/vram.md).

## Comment conserver mes choix ?

Les clics de la page de revue restent un brouillon.
L’export puis l’import du fichier de décisions enregistrent vos choix dans la base privée.
Le [guide de revue](docs/tutorial/revue-mots-cles.md) donne les étapes.

## Comment transporter les mots-clés ?

L’export crée des copies et des compagnons XMP, des fichiers de métadonnées séparés.
ExifTool a relu les champs sur deux copies HEIC. L’aller-retour digiKam reste à tester.
Les copies gardent leurs informations privées intégrées.
Consultez le [guide d’export](docs/tutorial/export-xmp.md).

## Pourquoi la mesure de qualité affiche-t-elle `null` ?

`null` signifie une valeur indéfinie, notamment faute de référence humaine.
Le corpus actuel contient 54 observations sur 3 photos et aucune annotation humaine d’évaluation remplie.
Un champ vide vérifié a un autre sens qu’un champ non annoté.
Consultez le [guide d’évaluation](docs/tutorial/evaluation-recherche.md).

## Où sont les visages, les lieux et la recherche par sens ?

Ces fonctions restent à développer. La recherche actuelle trouve des mots dans les propositions.
Il n’existe ni recherche vectorielle ni graphe d’événements implémenté.
La [feuille de route](ROADMAP.md) distingue les travaux livrés et prévus.

## Le projet remplace-t-il une galerie ?

Non. Il prépare des informations utilisables avec d’autres outils.
Le [comparatif d’architecture](docs/architecture/comparative-study.md) décrit le rôle de digiKam, Immich et ExifTool.

## Puis-je redistribuer le projet ?

Consultez la [licence intégrale du code](COPYING) et les [licences des composants et données](docs/legal/licenses.md).
Cette FAQ n’accorde aucune autorisation supplémentaire.

## Une commande échoue : où chercher ?

Consultez le [dépannage par symptôme](docs/manual/troubleshooting.md).
Les guides donnent aussi le résultat attendu et les limites de chaque étape.
