# Composant : Inventaire

[English](README.en.md)

**État dans 0.3.0a3 :** Implémenté. Le pilote enregistré porte sur 200 copies, dont 100 HEIC, sans erreur ni empreinte modifiée.

| Élément | Référence |
| --- | --- |
| Code réel | `photosemantique/inventory.py`, `exiftool.py`, `storage.py` |
| Entrée | Dossier photo en lecture seule ; ExifTool local facultatif. |
| Sortie | Base SQLite et manifeste JSONL facultatif. |

Une extension connue ne valide pas l’image. Les doublons détectés sont des copies exactes, pas des ressemblances.

JSONL contient un enregistrement JSON par ligne. Les résultats privés restent hors de Git.
Les originaux restent inchangés.

Consultez le [guide du traitement](../../docs/tutorial/phase-1.md), les [contrats réels](../../docs/architecture/contracts.md) et la [vue d’ensemble](../../docs/architecture/overview.md).
