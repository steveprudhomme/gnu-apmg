# Consulter l'aide des commandes

[Read command help in English](reference.en.md) · [Ouvrir le manuel](README.md)

Une commande est une action saisie dans un terminal.
L'option `--help` affiche ses paramètres sans analyser de photo.
Un paramètre précise un fichier ou une option.

1. Ouvrez PowerShell dans le dossier du dépôt.
2. Exécutez la commande correspondant à votre tâche.

| Tâche | Commande d'aide |
| --- | --- |
| Inventorier ou afficher un bilan | `python -m photosemantique --help` |
| Préparer, décrire ou lire du texte | `python -m photosemantique.phase2 --help` |
| Chercher un concept | `python -m photosemantique.taxonomy --help` |
| Relire les mots-clés | `python -m photosemantique.review --help` |
| Exporter ou annuler les compagnons XMP | `python -m photosemantique.xmp_export --help` |
| Mesurer la qualité ou préparer la page | `python -m photosemantique.evaluation --help` |
| Construire ou interroger l'index | `python -m photosemantique.search --help` |
| Préparer ou comparer l'essai digiKam | `python -m photosemantique.digikam_lab --help` |

Résultat attendu : l'aide affiche les options, puis le programme se termine.
Une sortie JSON utilise des clés stables en anglais pour les autres logiciels.
Les clés ne sont pas des instructions à traduire.
Les explications destinées aux personnes sont bilingues.

Les [guides pratiques du manuel](README.md#réaliser-une-tâche) montrent des commandes complètes.
Ils expliquent où conserver les sorties privées.
