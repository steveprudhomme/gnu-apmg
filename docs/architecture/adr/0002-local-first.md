# ADR-0002 : traiter les données privées localement

[English](0002-local-first.en.md)

**Statut : proposé.** Un ADR est un compte rendu de décision d’architecture.

## Contexte

Les photos, positions, identités et textes reconnus peuvent être privés.
Leur analyse ne doit pas dépendre d’un envoi à un service distant.

## Proposition

Acquérir les modèles avant l’analyse, par choix explicite.
Utiliser les outils locaux et ne pas envoyer les coordonnées à un service public.
Évaluer un référentiel local si le géocodage est développé.

## Conséquences

L’installation utilise davantage de stockage et de préparation.
Un essai réseau désactivé doit vérifier les traitements concernés.
Le blocage de connexions Python dans l’OCR ne prouve pas le confinement de tout le système.
Les logiciels de synchronisation restent indépendants du moteur.
Consultez la [confidentialité](../../../PRIVACY.md) et l’[architecture actuelle](../overview.md).
