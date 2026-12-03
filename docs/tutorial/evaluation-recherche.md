# Évaluer les propositions et rechercher des mots

[English](evaluation-search.en.md)

Ce guide utilise GNU APMG 0.3.0a3 et l’environnement Phase 2 existant.
Une référence humaine décrit ce qu’une personne a vérifié dans l’image.
Elle reste distincte des propositions du modèle et des décisions de mots-clés.
Les commandes utilisent PowerShell à la racine. Les chemins sont fictifs et identiques dans les deux langues.
Toutes les sorties restent privées, hors de Git et des dossiers sources.

![Les mêmes observations alimentent séparément l’évaluation et la recherche.](../images/evaluation-search.svg)

## Préparer les références

1. Définissez les fichiers d’analyse existants.

   ```powershell
   $analyses = @('D:\EtatPrive\analyses\vision.jsonl', 'D:\EtatPrive\analyses\ocr.jsonl')
   ```

   Résultat attendu : `$analyses` désigne vos fichiers JSONL, avec un enregistrement JSON par ligne.

2. Créez le fichier de références.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action PrepareEvaluation -ObservationFiles $analyses -Output 'D:\EtatPrive\annotations\references.json'
   ```

   Résultat attendu : chaque photo représentée a des champs non annotés (`null`).

3. Créez la page locale.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action EvaluationPage -ObservationFiles $analyses -References 'D:\EtatPrive\annotations\references.json' -Output 'D:\EtatPrive\page-001\index.html'
   ```

   Résultat attendu : une nouvelle page privée existe ; les références initiales restent inchangées.

L’option `-PreparedDirectories` ajoute des aperçus facultatifs depuis les dérivés Phase 2.
Le manifeste et l’empreinte du PNG sont vérifiés ; la limite est de 25 Mo d’aperçus.
La page sans aperçu exige de consulter la photo privée séparément.
Une photo sans aucune observation n’entre pas dans ce corpus.
Des exécutions incompatibles pour une même photo sont refusées.

## Annoter dans la page

![Les cases de relecture distinguent une absence vérifiée d’un champ non annoté.](../images/evaluation-form.svg)

1. Ouvrez `index.html` dans votre navigateur.

   Résultat attendu : la page affiche les photos représentées dans les analyses.

2. Renseignez « Annotateur / Annotator » avec votre nom ou pseudonyme.

   Résultat attendu : `annotation_actor` contient une identité déclarée, sans authentification.

3. Examinez la photo privée concernée.

   Résultat attendu : vous disposez d’une référence visuelle pour votre jugement.

4. Saisissez un libellé d’objet attendu par ligne.

   Résultat attendu : par exemple, `planeur` et `arbre` occupent deux lignes distinctes.

5. Cochez « Objets relus / Objects reviewed » après examen.

   Résultat attendu : une liste vide signifie maintenant une absence vérifiée (`[]`).

6. Transcrivez le texte dans l’ordre des observations JSONL.

   Résultat attendu : le texte de référence peut être comparé au texte proposé.

7. Cochez « Texte relu / Text reviewed » après examen.

   Résultat attendu : un champ vide signifie une absence vérifiée (`""`).

8. Évaluez la description dans sa section dédiée, si elle est disponible.

   Résultat attendu : adéquation et affirmation inventée ont chacune un jugement explicite.

9. Choisissez « Exporter les références / Export references ».

   Résultat attendu : le navigateur télécharge un fichier JSON ; aucun enregistrement automatique n’est effectué.

10. Conservez le téléchargement sous `D:\EtatPrive\annotations\references-reviewed.json`.

    Résultat attendu : les références relues ont un nom distinct du modèle initial.

Une case non cochée exporte `null`, même avec du texte saisi.
Ne fermez pas la page avant l’export : aucun brouillon n’est conservé.
Ne modifiez pas les identifiants ni l’empreinte du corpus.

## Calculer les mesures

1. Exécutez le calcul avec les références relues.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action Score -ObservationFiles $analyses -References 'D:\EtatPrive\annotations\references-reviewed.json' -Output 'D:\EtatPrive\rapports\evaluation-001.json'
   ```

   Résultat attendu : un nouveau rapport privé contient les mesures et leur couverture.

Le rapport doit rester hors des dossiers d’analyses et de références.
Une sortie existante est refusée.

| Mesure | Sens et limite |
| --- | --- |
| Précision des objets | Part des objets proposés qui correspondent aux références |
| Rappel des objets | Part des objets attendus retrouvés dans les propositions |
| F1 | Combinaison de précision et rappel, calculée sur les totaux du corpus |
| CER | Distance de correction divisée par le nombre de caractères de référence |
| WER | Distance de correction divisée par le nombre de mots de référence |
| Descriptions | Proportions des jugements humains d’adéquation et d’affirmations inventées |
| Couverture | Photos évaluées et références sans prédiction disponible |

Les objets sont comparés après normalisation des caractères Unicode, des espaces et de la casse.
Aucun synonyme ou traduction n’est ajouté automatiquement.
Le texte conserve casse et accents après normalisation Unicode et des espaces.
CER et WER peuvent dépasser 1. Un dénominateur nul donne `null`, même si des insertions sont comptées.
Les références sans prédiction sont signalées séparément et exclues des scores.
Une sortie OCR vide ne distingue pas absence de texte, échec ou traitement non lancé.
Le rapport ne mesure donc pas toute la couverture du pilote de 200 photos.

## Rechercher des propositions

1. Construisez un nouvel index privé.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action BuildSearch -ObservationFiles $analyses -Output 'D:\EtatPrive\index-001'
   ```

   Résultat attendu : `search.sqlite` et `sources.json` apparaissent.

2. Recherchez un mot.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action Search -Index 'D:\EtatPrive\index-001' -Query 'planeur' -Kind object -Limit 20
   ```

   Résultat attendu : les correspondances disponibles gardent leur statut `suggested` et leur provenance.

FTS5 est le moteur de recherche textuelle de SQLite.
Tous les mots de la requête sont recherchés ensemble ; les opérateurs ne sont pas exécutés comme des instructions.
La limite est de 1 à 12 termes, 500 caractères et 100 résultats.
Les types possibles sont `object`, `description` et `text`.
Le classement BM25 indique une pertinence textuelle, pas une confiance.
La recherche n’utilise ni vecteurs, traduction ni synonymes. Les décisions validées et les XMP ne sont pas indexés.
Un nouvel ensemble d’analyses exige un nouvel index ; aucune synchronisation automatique n’est disponible.

## Résultats et dépannage

Le bilan enregistré comprend cinq JSONL, 54 observations et trois photos, sans annotation humaine d’évaluation remplie.
Les mesures réelles restent `null`. Les tests connus utilisent des exemples fictifs, dont F1 = 0,5 et CER = 1/6.
Le [bilan de révision](../redaction/audit.md) donne les derniers résultats des tests et les limites restantes.
Les interactions ont été testées dans un navigateur simulé ; les contrôles visuels et d’accessibilité restent ouverts.

| Symptôme | Action | Résultat à vérifier |
| --- | --- | --- |
| Mesures `null` | Vérifiez les champs réellement relus. | Les champs non annotés restent distincts des absences vérifiées. |
| Source modifiée | Préparez un nouveau corpus cohérent. | Les empreintes correspondent aux entrées utilisées. |
| FTS5 absent | Utilisez une installation SQLite avec FTS5. | La création de l’index réussit sans extension téléchargée. |
| Aucun résultat | Vérifiez le mot et le filtre. | La requête vise le texte réellement proposé. |

Consultez le [dépannage par symptôme](../manual/troubleshooting.md) et la [référence des contrats](../architecture/contracts.md).
