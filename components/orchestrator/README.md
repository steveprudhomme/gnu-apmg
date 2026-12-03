# Composant : Orchestration : conception future

[English](README.en.md)

**État dans 0.3.0a3 :** L’orchestrateur général reste à développer. Des scripts enchaînent déjà certaines étapes.

| Élément | Référence |
| --- | --- |
| Code réel | `photosemantique/inventory.py` pour le scan / for scanning |
| Entrée | Configuration locale et tâches à traiter, selon la conception future. |
| Sortie | État des étapes et reprise, à spécifier. |

Un orchestrateur coordonne les traitements. Les scripts existants ne fournissent pas encore une file générale avec reprise de toutes les étapes.

JSONL contient un enregistrement JSON par ligne. Les résultats privés restent hors de Git.
Les originaux restent inchangés.

Consultez le [guide du traitement](../../docs/tutorial/phase-1.md), les [contrats réels](../../docs/architecture/contracts.md) et la [vue d’ensemble](../../docs/architecture/overview.md).
