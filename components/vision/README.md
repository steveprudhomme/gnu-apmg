# Composant : Vision locale

[English](README.en.md)

**État dans 0.3.0a3 :** Expérimental. Deux essais HEIC sur trois ont produit une réponse acceptée ; une réponse tronquée a été refusée.

| Élément | Référence |
| --- | --- |
| Code réel | `photosemantique/phase2.py` |
| Entrée | Dérivé vérifié et modèle `qwen3-vl:8b` local via Ollama. |
| Sortie | Descriptions et objets proposés en JSONL. |

Le statut reste `suggested` et la confiance `null`. Aucun essai ne prouve une précision générale.

JSONL contient un enregistrement JSON par ligne. Les résultats privés restent hors de Git.
Les originaux restent inchangés.

Consultez le [guide du traitement](../../docs/tutorial/phase-2.md), les [contrats réels](../../docs/architecture/contracts.md) et la [vue d’ensemble](../../docs/architecture/overview.md).
