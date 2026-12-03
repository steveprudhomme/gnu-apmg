# Résoudre un problème observé

[Read troubleshooting in English](troubleshooting.en.md) · [Ouvrir le manuel](README.md)

## Le programme ne trouve pas Python

1. Ouvrez le [guide d'installation](../../INSTALL.md).
2. Vérifiez le chemin de l'environnement Phase 2.

Résultat attendu : Python affiche sa version.
Ne supprimez pas `.venv-phase2` : ce chemin peut pointer vers un autre disque.

## Le dossier de sortie existe déjà

1. Choisissez un nouveau nom de sortie.
2. Relancez la même commande avec ce nom.

Résultat attendu : la sortie précédente reste intacte.
Ne supprimez pas un résultat privé pour contourner cette protection.

## L'export des références demande un annotateur

1. Renseignez **Annotateur / Annotator**.
2. Choisissez **Exporter les références / Export references**.

Résultat attendu : le navigateur propose un téléchargement JSON.
Vérifiez ce fichier avant de fermer la page.

## Le rapport affiche `null` pour un score

`null` signifie que la mesure n'est pas définie.
Une référence non annotée n'est pas une réponse fausse.

1. Ouvrez la [page décrite dans le guide d'évaluation](../tutorial/evaluation-recherche.md).
2. Annotez seulement les éléments que vous avez vérifiés.
3. Exportez les références.
4. Calculez un nouveau rapport avec cet export.

Résultat attendu : seules les références remplies contribuent aux mesures.
Un dénominateur nul peut laisser une mesure non définie.

## Les références ne correspondent plus aux analyses

1. Reprenez les fichiers d'analyse utilisés pour créer les références.
2. Vérifiez leur ordre dans la commande.

Résultat attendu : les mêmes observations et leur empreinte sont retrouvées.
Ne modifiez pas l'empreinte à la main.

## La recherche ne donne aucun résultat

1. Essayez un mot présent dans une observation.
2. Retirez le filtre de type si vous l'avez utilisé.

Résultat attendu : le texte correspondant apparaît avec son statut `suggested`.
`suggested` signifie « proposition », pas « fait validé ».
La recherche actuelle ne comprend pas les synonymes.

## digiKam n'affiche pas les mots-clés

1. Ouvrez le [protocole digiKam](../tutorial/digikam-lab.md).
2. Vérifiez la lecture des fichiers `image.ext.xmp`.

Résultat attendu : les compagnons sont associés aux copies du laboratoire.
N'écrivez pas dans les originaux pour corriger une lecture manquante.
