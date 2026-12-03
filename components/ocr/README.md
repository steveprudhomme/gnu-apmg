# Composant : Reconnaissance de texte

[English](README.en.md)

**État dans 0.3.0a3 :** Expérimental. Une mire et trois dérivés HEIC ont été traités avec PaddleOCR sur le processeur.

| Élément | Référence |
| --- | --- |
| Code réel | `photosemantique/phase2.py` |
| Entrée | Dérivé vérifié ; modèles locaux `PP-OCRv5_mobile_det` et `latin_PP-OCRv5_mobile_rec`. |
| Sortie | Texte proposé, polygones et scores bruts en JSONL. |

OCR signifie reconnaissance optique de caractères. Un score brut ne confirme pas le texte.

JSONL contient un enregistrement JSON par ligne. Les résultats privés restent hors de Git.
Les originaux restent inchangés.

Consultez le [guide du traitement](../../docs/tutorial/phase-2.md), les [contrats réels](../../docs/architecture/contracts.md) et la [vue d’ensemble](../../docs/architecture/overview.md).
