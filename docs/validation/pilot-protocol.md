# Protocole de validation privée

[English](pilot-protocol.en.md)

Un pilote est un essai limité avant un usage plus large.
La cible est de 100 à 200 photos privées choisies pour couvrir plusieurs situations.
Les photos et leurs résultats restent hors de Git.

## Préparer le corpus

1. Choisissez des copies avec des formats et des difficultés variés.

   Résultat attendu : formats, texte net ou flou, métadonnées absentes et noms Unicode sont représentés selon disponibilité.

2. Relevez indépendamment les fichiers et leurs empreintes avant l’essai.

   Résultat attendu : une liste privée permet de contrôler couverture et intégrité.

3. Notez les versions des outils et des modèles.

   Résultat attendu : les conditions de l’essai sont traçables.

La [procédure de lancement](pilot-runbook.md) fournit les conditions pratiques.
Une empreinte SHA-256 est calculée sur le contenu d’un fichier.
Un doublon exact partage ce contenu ; une ressemblance visuelle ne suffit pas.

## Critères d’inventaire

| Contrôle | Résultat attendu |
| --- | --- |
| Couverture | Chaque fichier admissible apparaît ou possède une erreur expliquée |
| Intégrité | Aucune différence d’empreinte avant et après |
| Copies exactes | Les copies introduites pour le test sont reconnues |
| Métadonnées | Les valeurs contrôlées correspondent à une lecture ExifTool directe |
| Erreurs et reprise | Aucun échec silencieux ; les interruptions sont décrites |

## Évaluer les analyses

Les références humaines restent distinctes des prédictions.
La [procédure d’évaluation](../tutorial/evaluation-recherche.md) calcule précision, rappel et F1 pour les objets.
Elle calcule CER et WER, les taux d’erreur sur caractères et mots, pour le texte reconnu.
Les descriptions reçoivent des jugements humains d’adéquation et d’affirmations inventées.

Les références sans prédiction sont comptées séparément et exclues des scores.
Les photos sans observation sont hors du corpus d’évaluation.
Aucun seuil acceptable ni pourcentage de précision ne doit être inventé.
La durée, la mémoire et les échecs doivent être séparés des mesures de qualité.
Le test réseau désactivé et la revue de confidentialité restent des preuves à consigner selon l’essai.

## État enregistré

L’inventaire a traité 200 copies, dont 100 HEIC, sans erreur ni empreinte modifiée.
La Phase 2 a préparé 10 HEIC et analysé 3 dérivés ; deux réponses de vision ont été acceptées.
Le corpus d’évaluation contient 54 observations sur 3 photos, sans référence humaine remplie.
Le [bilan de révision](../redaction/audit.md) donne les derniers résultats des tests et les limites restantes.
Ces résultats ne prouvent ni précision générale ni compatibilité visuelle digiKam.
