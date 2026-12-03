# Architecture actuelle

[English](overview.en.md)

GNU APMG 0.3.0a3 est un monolithe modulaire : un paquet Python organisé en modules aux rôles distincts.
Une interface en ligne de commande (CLI) permet de lancer les traitements.
Le flux principal est `inventory → phase2 → review → xmp_export`.
L’évaluation et la recherche lisent aussi les observations sans modifier les décisions.

| Module réel | Rôle | Sortie privée |
| --- | --- | --- |
| `inventory`, `exiftool`, `storage` | Inventaire et lecture des métadonnées | SQLite et JSONL facultatif |
| `phase2` | Préparation, vision locale et reconnaissance de texte (OCR) | PNG, manifeste et JSONL |
| `taxonomy` | Consultation des vocabulaires publics | Résultats de consultation |
| `review` | Candidats lexicaux et décisions humaines | Base de revue et page locale |
| `xmp_export` | Mots-clés acceptés sur copies | Images, compagnons XMP et journal |
| `digikam_lab` | Laboratoire d’interopérabilité | Copies et comparaison XML |
| `analysis_corpus` | Lecture vérifiée des observations | Instantané utilisé en mémoire |
| `evaluation` | Références humaines et mesures | JSON et page locale |
| `search` | Recherche par mots | Base SQLite FTS5 reconstructible |

JSONL contient un enregistrement JSON par ligne.
XMP stocke des métadonnées ; un compagnon XMP est séparé de l’image.
FTS5 est le moteur de recherche textuelle de SQLite.
Un résultat de recherche reste une proposition, avec sa provenance.

## Frontières et limites

Les sorties privées sont séparées des photos et de Git.
ExifTool est un processus local ; la vision contacte Ollama sur `127.0.0.1:11434`.
L’OCR utilise des modèles locaux. Le blocage des connexions Python ne remplace pas un pare-feu.
Le lecteur d’observations de revue est réutilisé par `analysis_corpus` ; les modules ne sont donc pas tous des exécutables indépendants.
Les versions d’interface doivent suivre le [contrat réellement implémenté](contracts.md).

L’orchestration complète, les visages, le géocodage, les vecteurs et le graphe d’événements restent prévus.
L’aller-retour digiKam attend une observation humaine. Les tests de fichiers ne le valident pas.

## Décisions et lectures

- [ADR-0001 : monolithe modulaire](adr/0001-modular-monolith.md).
- [ADR-0002 : traitement local](adr/0002-local-first.md).
- [Modèle de données réel et cibles](data-model.md).
- [Budget mémoire](vram.md).
- [Comparaison avec les outils existants](comparative-study.md).
- [Manuel par tâche](../manual/README.md).

Un ADR est un compte rendu de décision d’architecture. Les deux ADR gardent leur statut proposé.
