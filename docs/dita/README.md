# Utiliser le manuel DITA

[English](README.en.md)

DITA signifie Darwin Information Typing Architecture : un format XML de documentation par sujets.
Un sujet explique une idée, décrit une tâche ou fournit une référence.
Une carte organise ces sujets pour le lecteur.
Les sources visent **OASIS DITA 1.3 Technical Content**, en `fr-CA` et `en-CA`.

## Ouvrir la bonne source

- [Carte française du manuel](manual.fr-CA.ditamap).
- [Carte anglaise du manuel](manual.en-CA.ditamap).
- [Guides Markdown lisibles directement](../TUTORIEL.md).
- [Entrée générale du manuel](../manual/README.md).

Les cartes référencent uniquement de vrais sujets `.dita`.
Ces fichiers XML sont les sources du manuel structuré.
Le projet exporte ces sources DITA vers LaTeX et compile deux PDF.
LaTeX compose les documents ; aucune troisième rédaction manuelle n’est nécessaire.
Toutes les pages rendues et les commandes ont été vérifiées.
La conformité PDF/UA reste non vérifiée.
Un navigateur peut afficher leur XML brut ; cela ne constitue pas une publication mise en page.

## Trouver le besoin du lecteur

| Besoin Diátaxis | Type DITA | Sujets dans chaque langue |
| --- | --- | --- |
| Apprendre par un premier exemple | `task` | `installation.dita`, `inventory.dita` |
| Réaliser une tâche | `task` | `phase2.dita`, `review.dita`, `export.dita`, `rollback.dita`, `evaluation.dita`, `search.dita`, `troubleshooting.dita` |
| Vérifier une information | `reference` | `options.dita`, `diagnostics.dita` |
| Comprendre | `concept` | `introduction.dita`, `privacy.dita` |

Les 13 sujets par langue sont dans `fr-CA` et `en-CA`.
Chaque tâche possède des prérequis, des étapes avec une commande (`cmd`) et un résultat (`stepresult`).
Les blocs `codeblock` conservent les mêmes commandes PowerShell dans les deux langues.
La consigne de confidentialité est réutilisée par `conref`, une référence à un passage existant.
Sa source est `privacy.dita#privacy/private-output` dans chaque langue.

## Sources faisant autorité

Le code, les schémas et les résultats consignés déterminent le comportement documenté.
Les fichiers `.dita` sont les sources de ce manuel structuré.
Les Markdown restent des guides éditoriaux autonomes, lisibles sans outil DITA.
Aucun mécanisme de conversion ou de synchronisation bidirectionnelle n’est fourni.
Toute modification d’une procédure exige donc la revue des guides Markdown et des sujets DITA correspondants, dans les deux langues.
Les [contrats actuels](../architecture/contracts.md) et la [feuille de route](../../ROADMAP.md) permettent de vérifier les affirmations.

## Validation et limites

Les `DOCTYPE` utilisent les identifiants publics OASIS et les noms locaux `map.dtd`, `concept.dtd`, `task.dtd` et `reference.dtd`.
La validation doit utiliser les grammaires officielles hors ligne ; aucun téléchargement XML externe n’est nécessaire.
Les grammaires sont préparées hors Git par l’intégrateur.
La validité DTD, les liens et la parité doivent être contrôlés avant publication.
Le résultat de ces contrôles appartient au [bilan de révision](../redaction/audit.md).
Une validation DTD ne prouve ni qualité pédagogique, ni rendu accessible, ni conformité générale du produit.

Les contrôles clavier, contraste, écran étroit et lecteur débutant restent à réaliser.
Aucune conformité WCAG, ISO ou ASD-STE100 n’est annoncée.
Le texte intégral ISO/IEC/IEEE 26514:2022 est indisponible.

Référence primaire : [OASIS DITA 1.3, architecture de base](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base.html).
Les [règles de rédaction](../redaction/README.md) et les [exceptions documentaires](../redaction/exceptions.md) restent applicables.


## Lire les PDF générés

L’exportateur du projet produit maintenant les manuels [français](../../output/pdf/gnu-apmg-manual-fr.pdf) et [anglais](../../output/pdf/gnu-apmg-manual-en.pdf).
Il génère LaTeX depuis les éléments DITA utilisés ici.
XeLaTeX compile ces sources sans exécution de commandes externes.
Le [tutoriel de construction](../redaction/review-tutorial.md) explique le parcours et ses limites.
Aucun moteur général de publication DITA ni certification PDF/UA n’est annoncé.
