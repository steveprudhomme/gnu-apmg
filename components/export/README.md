# Composant : Export sur copies

[English](README.en.md)

**État dans 0.3.0a3 :** Implémenté pour les mots-clés acceptés ou corrigés. Relecture ExifTool vérifiée sur deux copies HEIC.

| Élément | Référence |
| --- | --- |
| Code réel | `photosemantique/xmp_export.py` |
| Entrée | Session de revue et dossier des images correspondantes. |
| Sortie | Plan, copies, compagnons XMP, sauvegardes et journal d’annulation. |

Un compagnon XMP stocke les métadonnées séparément. Les copies gardent les métadonnées intégrées privées ; le test digiKam reste ouvert.

JSONL contient un enregistrement JSON par ligne. Les résultats privés restent hors de Git.
Les originaux restent inchangés.

Consultez le [guide du traitement](../../docs/tutorial/export-xmp.md), les [contrats réels](../../docs/architecture/contracts.md) et la [vue d’ensemble](../../docs/architecture/overview.md).
