# ADR-0001 : monolithe modulaire

[English](0001-modular-monolith.en.md)

**Statut : proposé ; mise en œuvre partielle observable dans le code.**
Un ADR est un compte rendu de décision d’architecture.

## Contexte

Un mainteneur doit pouvoir tester les traitements sans administrer plusieurs serveurs.
Le paquet Python actuel regroupe déjà des modules aux rôles distincts.

## Proposition

Conserver un dépôt unique et des interfaces de commande documentées.
Échanger des fichiers JSONL, avec un enregistrement JSON par ligne, quand cette séparation aide les traitements.
Ollama reste un processus local distinct.

## Conséquences

L’installation et les tests demandent moins de services.
Les imports partagés exigent une surveillance du couplage entre modules.
Le code actuel ne prouve pas l’approbation formelle de cet ADR.
Consultez l’[architecture réelle](../overview.md).
