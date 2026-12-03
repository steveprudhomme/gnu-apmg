# Rédiger une aide claire pour GNU APMG

[Read the English writing guide](README.en.md) · [Ouvrir le manuel](../manual/README.md)

## Aider le lecteur à réussir une tâche

La documentation vise une personne au début du secondaire.
Elle doit pouvoir trouver une action, la comprendre et vérifier son résultat.
Ces règles couvrent le manuel, les README, les guides techniques et les notes de version.
Elles couvrent aussi les formulaires GitHub, les messages d'erreur et l'aide dans les outils.

1. Indiquez la tâche du lecteur dans le titre.
2. Définissez chaque terme technique au premier emploi.
3. Numérotez les actions dans leur ordre d'exécution.
4. Donnez une seule action par étape.
5. Placez chaque condition avant son action.
6. Indiquez un résultat que le lecteur peut vérifier.
7. Mettez à jour le français et l'anglais ensemble.
8. Comparez les exemples, chemins, unités et résultats dans les deux langues.

Résultat attendu : le lecteur peut expliquer ce que la procédure a changé.

## Choisir des phrases et des mots simples

Visez au plus 20 mots par phrase de procédure.
Visez au plus 25 mots par phrase explicative.
Gardez les commandes exactes, même si elles sont longues.
Expliquez leur but avec une phrase simple.
La longueur seule ne prouve pas le niveau de lecture.

| Terme stable | Explication simple |
| --- | --- |
| Photo originale | Fichier de départ. L'analyse ne le modifie pas. |
| Copie de travail | Nouveau fichier utilisé pour un essai. |
| Métadonnées | Informations qui décrivent une photo. |
| Empreinte SHA-256 | Code calculé sur un fichier pour vérifier si ses octets ont changé. |
| Proposition | Résultat automatique qui attend une décision humaine. |
| Décision humaine | Choix explicite enregistré par une personne. |
| Compagnon XMP | Fichier placé avec une copie pour garder ses annotations. |
| Référence humaine | Réponse vérifiée utilisée pour mesurer une erreur. |
| Index | Copie organisée de textes pour les retrouver rapidement. |

Employez **ouvrir** pour une page ou un menu.
Employez **choisir** pour une option et **cocher** pour une case.
Reprenez le libellé affiché, comme **Exporter les références / Export references**.
Ne traduisez pas les noms de commandes ou les clés JSON.
JSON est un format de texte structuré utilisé par les outils.

## Organiser les pages selon le besoin

Le manuel suit [Diátaxis, méthode d'organisation des guides](https://diataxis.fr/start-here/).

| Besoin du lecteur | Type de page |
| --- | --- |
| Apprendre en réalisant un premier exemple | Tutoriel |
| Réaliser une tâche précise | Guide pratique |
| Vérifier une option ou un format | Référence |
| Comprendre une décision ou un mécanisme | Explication |
| Résoudre un problème observé | Dépannage par symptôme |

## Rendre le contenu accessible

La cible est [WCAG 2.2, niveau AA](https://www.w3.org/TR/WCAG22/).
Le projet ajoute le [critère 3.1.5 de niveau AAA, sur la lecture](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html).
Ajoutez une explication simple aux passages complexes.
Un schéma utile doit aussi être décrit en texte.

1. Donnez des titres qui annoncent leur contenu.
2. Donnez aux liens un nom compréhensible sans la phrase voisine.
3. Décrivez l'information utile de chaque image.
4. Vérifiez les commandes au clavier.
5. Vérifiez le contraste des textes et des commandes.
6. Vérifiez la page sur un écran étroit.
7. Demandez à un lecteur débutant de suivre une procédure.
8. Notez le résultat observé et les difficultés.

Le contrôle automatique ne remplace pas ces essais.
Un essai non réalisé reste **à faire** dans le [bilan de revue](audit.md).

## Sources et limites

Les règles sont adaptées du [guide de GNU Rebuild The Sky](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md).
Le fichier consulté porte l'identifiant `94aaf6b222680e3a252a071ea707773234305df2`.

| Référence | Usage dans GNU APMG |
| --- | --- |
| [CAN-ASC-3.1:2025, langage clair](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Aider à trouver, comprendre et utiliser l'information. |
| [Programmes scolaires du Québec](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programme-formation-ecole-quebecoise) | Adapter les explications au début du secondaire. |
| [Simple French, projet indépendant](https://github.com/quantumsheep/simple-french) | Repère pratique ; aucune autorité normative revendiquée. |
| [ASD-STE100, édition 9](https://www.asd-ste100.org/STE_downloads.html) | Référence de rédaction anglaise ; contrôle complet du dictionnaire non réalisé. |
| [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) | Cible pour le contenu du manuel ; vérification formelle ouverte. |

Le kit fourni contient un inventaire, des liens et un script.
Il ne contient pas les publications complètes.
Son script n'a pas été exécuté pendant cette revue.
Les textes des éditeurs ne sont pas redistribués.
Leur accès gratuit ne donne pas automatiquement un droit de copie.

Le texte intégral ISO n'a pas été consulté.
Aucune conformité intégrale WCAG, STE ou ISO n'est annoncée.
Les [exceptions documentées](exceptions.md) protègent les licences, les archives et les données officielles.


## Appliquer la présentation graduée aux README

Le premier écran vise une compréhension en 30 secondes.
Présentez la mission en une ou deux phrases.
Précisez le périmètre, la gratuité, le caractère libre et la licence exacte.
Montrez ensuite un exemple, les prérequis et le démarrage rapide.
Étiquetez les fonctions prévues et les limites de développement.
Liez les règles de contribution, de conduite, les changements et le vrai suivi des problèmes.
L'objectif exige un essai lecteur ; compter les phrases ne mesure pas le temps de lecture.


La grille suivante est obligatoire pour les README d’entrée du projet.
Elle reprend les sept rubriques demandées par le mainteneur.

| Rubrique | Contenu à vérifier |
| --- | --- |
| Titre et mission | Nom clair, accroche, mission en une ou deux phrases, périmètre et exclusions explicites. |
| Gratuité et licence | Logiciel libre, open source et gratuit dès l’en-tête ; licence exacte et lien vers `COPYING`. |
| Aperçu | Illustration décrite et sortie réelle d’une commande, selon le type d’outil. |
| Fonctions et prérequis | Listes de fonctions actuelles et prévues ; versions, systèmes et besoins matériels connus. |
| Démarrage rapide | Exemple minimal réutilisable ; installation courte ou lien vers `INSTALL.md`. |
| Statut | Maturité, cadence réelle des publications et limites connues. |
| Ressources | Liens vers contribution, conduite, changements et canaux réellement disponibles. |

Placez d’abord la décision du visiteur : comprendre le projet et choisir un premier essai.
Gardez les détails des pilotes dans les guides spécialisés.
Ne présentez pas une fonction prévue comme une exclusion permanente.
Si un minimum matériel est inconnu, indiquez-le au lieu d’en inventer un.
Après révision, comparez les exemples et leurs résultats dans les deux langues.
Le [tutoriel illustré](review-tutorial.md#réviser-la-porte-dentrée-du-projet) décrit cette revue.

## Maintenir DITA et les sorties imprimées

Utilisez les cartes et sujets [OASIS DITA 1.3](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base.html) pour le manuel.
Mettez à jour les sujets français et anglais ensemble.
Validez les structures avec les grammaires officielles avant publication.
Régénérez PDF, HTML5, man et Info depuis les cartes DITA après une modification.
Le [tutoriel de construction](review-tutorial.md) explique les outils de publication et leurs limites.

Les descriptions essentielles des SVG restent dans les sujets DITA, pour être aussi lisibles dans Info et man.
Gardez les identifiants des sujets, réutilisations et commandes stables dans les deux langues.
