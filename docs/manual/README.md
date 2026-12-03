# Choisir une tâche dans GNU APMG

[Open the English manual](README.en.md) · [Lire les règles de rédaction](../redaction/README.md)

GNU APMG décrit des photos sur votre ordinateur.
Il propose des textes et des mots-clés.
Une personne choisit ce qui est correct.
Le logiciel est une préversion : toutes les fonctions prévues ne sont pas disponibles.

## Apprendre avec un exemple

Un tutoriel guide un premier essai.
Utilisez des copies et gardez les photos privées hors du dépôt Git.
Git enregistre l'historique des fichiers du projet.

- [Faire un premier inventaire de photos](../tutorial/phase-1.md).
- [Préparer une photo et obtenir des propositions](../tutorial/phase-2.md).
- [Choisir des mots-clés dans les référentiels](../tutorial/taxonomie.md).

## Réaliser une tâche

Un guide pratique mène à un résultat précis.

- [Installer les outils nécessaires](../../INSTALL.md).
- [Relire et exporter des décisions de mots-clés](../tutorial/revue-mots-cles.md).
- [Créer des compagnons XMP sur des copies](../tutorial/export-xmp.md).
- [Mesurer des erreurs et rechercher des textes](../tutorial/evaluation-recherche.md).
- [Préparer un essai digiKam sur deux copies](../tutorial/digikam-lab.md).

Un compagnon XMP est un fichier qui garde des annotations près d'une photo.
L'export actuel n'écrit pas dans les photos originales.

## Vérifier un détail

Une référence décrit les commandes et les formats.

- [Consulter les options avec l'aide des outils](reference.md).
- [Consulter les formats de données](../architecture/data-model.md).
- [Consulter les échanges entre modules](../architecture/contracts.md).
- [Consulter les catégories de photos](../ontology/TAXONOMIE-PERSONNELLE.md).

## Comprendre le fonctionnement

Une explication présente les raisons d'un choix.

- [Comprendre le parcours d'une photo](../architecture/overview.md).
- [Comprendre les limites de mémoire des modèles](../architecture/vram.md).
- [Comprendre le futur traitement local des lieux](../architecture/offline-geocoding.md).
- [Comprendre la protection des données privées](../../PRIVACY.md).

## Résoudre un problème

[Ouvrir le dépannage par symptôme](troubleshooting.md).
Le dépannage commence par ce que vous observez.
Il donne une action sûre et le résultat attendu.

## Vérifier une procédure avec un débutant

1. Choisissez une copie de photo fictive ou non privée.
2. Ouvrez le même tutoriel dans chaque langue.
3. Suivez une action à la fois.
4. Comparez les chemins, les unités et le résultat attendu.
5. Notez les étapes qui demandent une explication.

Le [bilan de revue](../redaction/audit.md) indique les vérifications réalisées.
Les essais non réalisés restent ouverts.

## Choisir un format du manuel

Les cartes DITA font autorité pour les quatre publications.
Les guides Markdown restent des pages autonomes ; leur synchronisation exige une revue bilingue.

| Besoin | Format |
| --- | --- |
| Lire ou imprimer un document | PDF |
| Naviguer dans les sujets | HTML5 |
| Consulter une commande au terminal | man, section 1 |
| Parcourir le manuel textuel et ses renvois | GNU Info |

Les sorties 0.4.0a1 sont dans `../publication-manuels/0.4.0a1-final-checked/{fr-CA,en-CA}/{pdf,html5,man,info}`, depuis la racine du dépôt.
Consultez les [sources DITA](../dita/README.md) et le [tutoriel de construction sans LaTeX](../redaction/review-tutorial.md).
Les essais débutants et les certifications d’accessibilité restent ouverts.
