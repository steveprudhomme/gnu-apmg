# Trouver un concept dans les vocabulaires

[English](taxonomie.en.md)

Un concept est un sujet avec un identifiant stable et une définition.
Ce tutoriel consulte les vocabulaires publics ; il ne lit aucune photo.
Prérequis : Python disponible depuis la racine du projet.

1. Ouvrez le [catalogue local filtrable](../ontology/catalogue.html).

   Résultat attendu : les colonnes française et anglaise, les parents et les identifiants sont visibles.

2. Recherchez `mariage`.

   Résultat attendu : les résultats permettent de distinguer cérémonie et institution par leur identifiant.

3. Lisez la définition du concept retenu.

   Résultat attendu : le sens correspond à votre besoin, sans fusion des homonymes.

4. Consultez l’exemple Getty depuis PowerShell.

   ```powershell
   python -X utf8 -m photosemantique.taxonomy planeur --source getty
   ```

   Résultat attendu : `gliders (aircraft)` conserve l’identifiant Getty `300211102`.

5. Vérifiez la reproductibilité des catalogues.

   ```powershell
   python -X utf8 scripts/build_taxonomy.py --check
   ```

   Résultat attendu : les fichiers générés correspondent aux sources figées, sans modification.

La commande sans `--check` reconstruit les fichiers générés ; elle n’est pas nécessaire pour consulter les concepts.
Les sources et leurs empreintes sont conservées dans la [provenance des vocabulaires](../../third_party/vocabularies/README.md).
Les libellés officiels restent inchangés. Getty sépare les traductions françaises éditoriales des noms officiels anglais.

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| Mot ambigu | Lisez la définition et les parents. | Le sens choisi est justifié. |
| Français absent | Consultez le libellé anglais disponible. | Aucune traduction officielle n’est inventée. |
| Concept retiré | Gardez-le pour l’histoire seulement. | Les nouveaux choix utilisent les concepts actifs. |
| `--check` échoue | Examinez les différences et la provenance. | Aucun fichier généré n’est corrigé à la main. |

Consultez le [guide personnel](../ontology/TAXONOMIE-PERSONNELLE.md), la [revue](revue-mots-cles.md) et les [exceptions des catalogues](../redaction/exceptions.md).
