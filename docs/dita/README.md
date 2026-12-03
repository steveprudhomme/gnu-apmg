# Maintenir le manuel DITA

[English](README.en.md) · [Choisir une tâche](../manual/README.md)

DITA est un format XML de documentation par sujets.
Les cartes organisent les sujets OASIS DITA 1.3 en français canadien et anglais canadien.
Elles font autorité pour PDF, HTML5, man et GNU Info.

## Ouvrir la bonne source

- [Carte française](manual.fr-CA.ditamap).
- [Carte anglaise](manual.en-CA.ditamap).
- [Référence française des commandes](fr-CA/commands.dita).
- [Référence anglaise des commandes](en-CA/commands.dita).
- [Guide de rédaction et de publication](../redaction/review-tutorial.md).

Les guides Markdown restent lisibles dans GitHub.
Ils sont relus avec DITA ; aucune synchronisation automatique depuis Markdown n’est fournie.

## Choisir où modifier

| Besoin | Source |
| --- | --- |
| Ajouter ou corriger une tâche | Sujets partenaires dans `fr-CA/` et `en-CA/` |
| Changer l’ordre de lecture | Les deux cartes `manual.*.ditamap` |
| Corriger une commande ou une option | Sections de `commands.dita` |
| Corriger une consigne réutilisée | Cible du `conref`, par exemple `privacy/private-output` |
| Illustrer une procédure | SVG dans `images/`, texte alternatif et description dans le sujet |
| Corriger la conversion textuelle | `scripts/dita_text_formats.py` et ses tests |

Les types `task`, `reference` et `concept` séparent procédures, références et explications.
Les tâches donnent une action par étape, puis un résultat vérifiable.
Les identifiants restent stables dans les deux langues.
Les exemples gardent les mêmes commandes, chemins fictifs, unités et résultats.

`overview.dita` contient la présentation, le schéma du parcours photo et sa légende.
Ces contenus étaient auparavant ajoutés par l’exportateur LaTeX.
`review.dita` contient une procédure illustrée sans photo ni donnée privée.
Les informations essentielles des figures restent lisibles sans image, notamment dans Info.

## Déclarer une commande publique

Chaque section `outputclass="command"` de `commands.dita` produit une page man.
Son identifiant ASCII détermine le nom du fichier, par exemple `gnu-apmg-phase2-prepare.1`.
Il reste identique dans les deux langues.
Le titre et le synopsis donnent la commande réellement exécutable.
Le nom du fichier man ne crée aucun nouvel exécutable.

Une section contient fonction, syntaxe, paramètres, contraintes et exemple.
Les classes `purpose`, `syntax` et `example` identifient ces contenus pour les contrôles.
Les exemples Python sont vérifiés par leurs analyseurs, sans exécuter les opérations privées.
Les exemples PowerShell sont comparés aux déclarations des scripts.
Ces contrôles ne prouvent pas une exécution sur un jeu de photos.

## Construire les quatre formats

Prérequis : Python 3.12 ou plus, DITA-OT 4.4.2, Java 17 ou plus et GNU Texinfo.
DITA-OT produit HTML5 et PDF2 avec Apache FOP.
Le générateur Python standard produit Texinfo et roff depuis les mêmes cartes.
GNU Texinfo compile les fichiers Info ; aucun fichier `.info` n’est écrit à la main.
La publication utilise les outils locaux natifs ou Ubuntu dans WSL, sans LaTeX.
Les outils et leur configuration JSON restent hors Git.

```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1-final-checked'
```

Le nom historique du script reste compatible avec la publication des quatre formats.
`Publish-Manual.ps1` est l’entrée directe ; `Setup-ManualPublication.ps1` prépare la configuration locale WSL.
Les [options complètes](fr-CA/commands.dita) expliquent les chemins et les outils.
Le dossier de sortie doit être neuf.

Résultat attendu sous le dossier demandé :

| Dossier de langue | Publication |
| --- | --- |
| `fr-CA/pdf/` | `gnu-apmg-manual-fr.pdf` |
| `en-CA/pdf/` | `gnu-apmg-manual-en.pdf` |
| `fr-CA/html5/`, `en-CA/html5/` | Entrée `index.html` et ressources locales |
| `fr-CA/man/`, `en-CA/man/` | Une page `.1` par commande déclarée |
| `fr-CA/info/` | `gnu-apmg.texi`, puis `gnu-apmg-fr.info` compilé |
| `en-CA/info/` | `gnu-apmg.texi`, puis `gnu-apmg-en.info` compilé |

Les sorties de version restent dans `../publication-manuels/0.4.0a1-final-checked/`, hors Git.
Les chemins partent de la racine du dépôt.
Les anciennes sources LaTeX ont été retirées après vérification du PDF FOP.

## Vérifier avant publication

```powershell
python scripts/validate_dita.py
python -m unittest discover -s tests -p test_dita_text_formats.py
```

Le premier contrôle vérifie les liens, les réutilisations et la parité des commandes.
La validation DTD exige les grammaires officielles locales, avec `--grammars`.
Le générateur refuse les éléments inconnus, les cibles hors source et les cycles de réutilisation.
Il traite le sous-ensemble DITA du projet ; ce n’est pas un moteur DITA général.

La lecture dans Info et man, le rendu PDF et les liens HTML5 exigent des contrôles distincts.
Les résultats observés appartiennent au [bilan](../redaction/audit.md).
Les essais débutants, WCAG, PDF/UA et les vérifications ISO ne sont pas déduits des tests automatiques.
