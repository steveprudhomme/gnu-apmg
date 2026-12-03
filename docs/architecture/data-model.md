# Où sont conservées les données ?

[English](data-model.en.md)

Une empreinte SHA-256 identifie le contenu d’un fichier.
Plusieurs chemins peuvent désigner le même contenu. Ils restent des emplacements distincts.
Les tables réelles sont définies par la [migration SQL](../../photosemantique/migrations/0001_inventory.sql).

| Stockage réel | Contenu | Limite |
| --- | --- | --- |
| Image originale | Métadonnées intégrées d’origine | Lecture seule |
| Inventaire SQLite | `assets`, `file_locations`, `scans`, `scan_items`, `source_metadata`, `schema_migrations` | Base privée, hors des photos |
| JSONL Phase 2 | Propositions et provenance, régions OCR | Aucun fait confirmé automatiquement |
| `review.sqlite` | `metadata`, `batches`, `decisions` | Historique de mots-clés séparé |
| Lot XMP | Copies, compagnons, sauvegardes et journal | Pas de description, OCR, identité ou GPS ajoutés |
| Références et rapports JSON | Annotations humaines et mesures | `null` distingue le non-annoté |
| Index FTS5 | Propositions recherchables et sources | Reconstructible, sans décisions validées |

SQLite est une base locale. JSONL contient un enregistrement JSON par ligne.
OCR désigne la reconnaissance optique de caractères. XMP est un format de métadonnées.
FTS5 permet une recherche par mots dans SQLite.

La dernière décision de revue donne l’état courant, sans écraser les analyses initiales.
Un acteur déclaré n’est pas une identité authentifiée.
Les journaux ne sont pas protégés contre toute édition directe des fichiers.

## Ce qui reste une cible

Le graphe de relations entre photos, les événements, les personnes identifiées et les lieux résolus ne sont pas implémentés.
Les vecteurs, des représentations numériques pour chercher par proximité, restent aussi prévus.
Aucune table cible ne doit être présentée comme une migration existante.
Le [contrat d’échange](contracts.md) décrit les champs actuels.
