# Réviser une page et produire le manuel

[Read the English review tutorial](review-tutorial.en.md) · [Ouvrir les règles de rédaction](README.md)

## Comprendre le parcours

![Deux langues alimentent le manuel DITA, puis les sources LaTeX et les PDF vérifiés.](../images/documentation-paths.svg)

Le schéma sépare la rédaction et les vérifications.
Les sujets DITA organisent le manuel.
LaTeX décrit sa mise en page imprimée.
Les guides Markdown restent lisibles dans GitHub.
Ces sources sont maintenues ensemble ; aucune conversion automatique depuis Markdown n'est annoncée.

## Réviser une page active

1. Ouvrez les deux versions de la page.
2. Écrivez la tâche du lecteur dans le titre.
3. Définissez les termes techniques nécessaires.
4. Donnez une action par étape.
5. Indiquez le résultat attendu.
6. Comparez les commandes et les unités dans les deux langues.
7. Décrivez l'information utile des images.
8. Exécutez `python scripts/check_documentation.py`.

Résultat attendu : aucune traduction absente et aucun lien local cassé.
Un avertissement de phrase longue demande une relecture, pas une suppression automatique.

## Réviser un README

1. Présentez la mission en une ou deux phrases.
2. Mentionnez la gratuité, le caractère libre et la licence.
3. Donnez un exemple de sortie clairement identifié.
4. Distinguez les fonctions disponibles des fonctions prévues.
5. Indiquez les prérequis et le statut de développement.
6. Ajoutez un démarrage rapide vérifiable.
7. Liez les guides et les moyens de contribuer.

Résultat attendu : le lecteur trouve rapidement si le projet répond à son besoin.
L'objectif de 30 secondes n'est pas une mesure réalisée.

## Vérifier les sources DITA

DITA est un format de documentation par sujets.
Une carte organise les sujets français et anglais.
Une tâche contient des actions et leurs résultats vérifiables.
Une référence décrit les options.
Une explication décrit les raisons d'un choix.

1. Modifiez les sujets correspondants dans `docs/dita/fr-CA/` et `docs/dita/en-CA/`.
2. Exécutez `python scripts/validate_dita.py`.
3. Exécutez la validation DTD avec les [grammaires locales préparées](audit.md#refaire-les-contrôles).

Résultat attendu : les liens, les réutilisations et les structures DITA sont valides.
La validation ne juge pas la clarté de vos explications.

## Produire les deux PDF

Le poste de travail dispose de XeLaTeX dans TeX Live 2026.
Aucun nouvel outil TeX global n'a été installé pour cet essai.

1. Ouvrez PowerShell dans le dossier du dépôt.
2. Exécutez la compilation :

```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe'
```

3. Ouvrez le [PDF français](../../output/pdf/gnu-apmg-manual-fr.pdf).
4. Ouvrez le [PDF anglais](../../output/pdf/gnu-apmg-manual-en.pdf).
5. Vérifiez les tableaux, commandes, caractères et numéros de page.

Résultat attendu : deux manuels avec sommaire et liens entre les sujets.
Le script produit les sources dans `docs/manual/latex/`.
Il compile deux fois pour résoudre le sommaire et les liens.
L'exécution de commandes externes depuis TeX est désactivée.
Le [manifeste des sources et PDF](../../output/pdf/manifest.json) permet de repérer une sortie périmée.

L'exportateur traite les éléments DITA utilisés par ce manuel.
Il n'est pas un moteur DITA général.
Un élément non pris en charge produit un refus explicite.
Les PDF ne sont pas certifiés PDF/UA.

## Garder une preuve honnête

1. Notez les contrôles réellement réalisés dans le [bilan](audit.md).
2. Laissez ouverts les essais non réalisés.
3. Enregistrez les changements dans un commit distinct.

Résultat attendu : le prochain lecteur distingue faits, objectifs et limites.
