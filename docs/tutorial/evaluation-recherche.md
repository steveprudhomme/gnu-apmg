# Évaluation et recherche locale — 0.3.0a1

[English guide](evaluation-search.en.md) · [Changements](../../CHANGELOG.md)

## 1. Plan et séparation des preuves

Le commit `269929e` précède le code du jalon Q ; `fcc13c2` précise la documentation bilingue et le versionnement. Les fichiers source sont les JSONL existants de Phase 2, validés par leur schéma. Les photos, modèles et analyses ne sont pas relancés. Tous les résultats doivent rester hors des sources et de Git, dans de nouveaux fichiers/dossiers.

![Évaluation et recherche : deux usages séparés](../images/evaluation-search.svg)

Le schéma est synthétique ; aucune photographie, annotation privée ou capture d'écran n'est publiée.

## 2. Préparer les références humaines

Depuis PowerShell à la racine du dépôt, adapter les chemins fictifs :

```powershell
$analyses = @('D:\EtatPrive\analyses\vision.jsonl', 'D:\EtatPrive\analyses\ocr.jsonl')
& .\scripts\Invoke-AnalysisTools.ps1 -Action PrepareEvaluation `
  -ObservationFiles $analyses -Output 'D:\EtatPrive\annotations\references.json'
```

Le JSON créé contient une ligne par photo représentée dans les analyses, identifiée par SHA-256. Renseigner `annotation_actor` avec le nom ou pseudonyme de l'annotateur. Ce champ est déclaratif, pas une authentification. Pour chaque photo, consulter son aperçu privé puis renseigner :

| Champ | Référence humaine |
| --- | --- |
| `objects` | Liste de libellés attendus, par exemple `["planeur", "arbre"]` ; `[]` signifie absence vérifiée. |
| `ocr_text` | Transcription vérifiée, dans l'ordre de lecture du JSONL ; `""` signifie absence vérifiée. |
| `description_adequate` | `true`/`false` après lecture de la description produite et de l'image. |
| `description_hallucination` | `true` si la description contient une affirmation visuelle inventée, sinon `false`. |

**`null` signifie toujours non annoté.** Les références ne sont jamais préremplies avec les propositions de l'IA. Ne pas changer les identifiants, la liste des photos ou l'empreinte du corpus. Les fichiers JSONL de deux exécutions différentes pour une même photo sont refusés lorsque leur provenance diffère ; évaluer chaque exécution séparément. Les descriptions multiples sont refusées.

## 3. Calculer et interpréter

```powershell
& .\scripts\Invoke-AnalysisTools.ps1 -Action Score -ObservationFiles $analyses `
  -References 'D:\EtatPrive\annotations\references.json' `
  -Output 'D:\EtatPrive\rapports\evaluation-001.json'
```

L'emplacement du rapport doit être extérieur au dossier des références et aux dossiers des analyses. Un rapport existant n'est jamais remplacé.

- Objets : précision, rappel et F1 micro, avec nombres de vrais positifs, faux positifs et faux négatifs par libellé. Comparaison des libellés après normalisation Unicode NFC, espaces et casse ; aucune équivalence automatique « avion = aéronef », traduction ou synonyme.
- OCR : distance d'édition de Levenshtein, CER = erreurs/caractères de référence et WER = erreurs/mots de référence, agrégées sur le corpus annoté. Unicode NFC et espaces normalisés, casse et accents conservés. L'ordre est celui des observations JSONL ; pas de réordonnancement spatial inventé. CER/WER peuvent dépasser 1 ; un dénominateur nul donne `null`, avec les insertions néanmoins comptées.
- Descriptions : taux de jugements humains d'adéquation et d'hallucination, avec dénominateurs distincts. Une case non évaluée n'est jamais un succès.
- Couverture : dénombrement des photos évaluées et des références sans prédiction disponible. Ces absences sont exclues des scores et signalées séparément, ce qui peut favoriser les seuls cas réussis : lire les comptes avant toute conclusion.

Limites : une exécution OCR vide ne produit pas de ligne et ne peut pas être distinguée d'un échec ou d'une absence d'exécution. Une photo sans aucune observation est hors du corpus ; ce rapport ne mesure donc pas la couverture complète du pilote de 200 photos. Pas de mesure de détection des boîtes OCR, de géocodage ou de visages. Le calcul est borné en taille pour éviter les traitements quadratiques démesurés. Le rapport ne modifie aucune décision de revue et ne valide aucune métadonnée.

## 4. Rechercher les observations

```powershell
& .\scripts\Invoke-AnalysisTools.ps1 -Action BuildSearch -ObservationFiles $analyses `
  -Output 'D:\EtatPrive\index-001'
& .\scripts\Invoke-AnalysisTools.ps1 -Action Search -Index 'D:\EtatPrive\index-001' `
  -Query 'planeur' -Kind object -Limit 20
```

L'index privé contient `search.sqlite` et `sources.json`, avec empreintes des entrées. Les requêtes lisent la base sans la modifier. Tous les mots saisis sont recherchés ensemble ; opérateurs SQL/FTS et ponctuation ne sont pas exécutés comme des instructions. De 1 à 12 termes, 500 caractères au plus ; résultats bornés à 100. Le filtrage `object`, `description` ou `text` est facultatif.

Chaque résultat conserve identifiant de photo et d'observation, type, texte, statut `suggested`, outil, version et empreinte de modèle. Le classement BM25 n'est pas un score de confiance. `ecole` peut retrouver `école` grâce au tokenizer Unicode de [SQLite FTS5](https://www.sqlite.org/fts5.html). Cela reste une recherche de mots : pas de vecteurs, traduction ou compréhension des synonymes. Les décisions validées et les XMP ne sont pas indexés. Reconstruire un nouvel index après de nouvelles analyses ; aucune synchronisation automatique.

L'index contient des textes potentiellement personnels : ne pas le publier. Aucun serveur Web, service distant, reconnaissance faciale ou téléchargement n'est démarré. Ne pas ouvrir une base reçue d'une source non fiable.

## 5. Vérification

Les tests utilisent des observations fictives et des réponses connues : F1 de 0,5, une substitution dans `C-FABC`, absence d'annotations, refus des sources modifiées, mélanges d'exécutions et chemins privés inadmissibles ; recherche accentuée et intégrité de la base. Ces chiffres ne décrivent pas vos photos. Le bilan réel du jalon est dans [ROADMAP.md](../../ROADMAP.md).
