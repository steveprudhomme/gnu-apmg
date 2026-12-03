# Gouvernance et décisions

[English](GOVERNANCE.en.md)

Le mainteneur fondateur est [Steve Prud’homme](https://github.com/steveprudhomme).
Les autres rôles disponibles figurent dans la [liste des mainteneurs](MAINTAINERS.md).
Le projet est public et expérimental, en version 0.3.0a3.

## Décider

Une Pull Request (PR) propose une modification à relire.
Les petits changements passent par une PR.
Les choix d’architecture importants utilisent aussi un compte rendu de décision (ADR).
Les [ADR existants](docs/architecture/overview.md) gardent leur statut explicite.

Les changements de licence, de confidentialité ou d’export exigent une discussion avant intégration.
Sans autre personne disponible, le mainteneur décrit sa décision et ses risques.
Une faille peut nécessiter un échange privé avant publication.

## Relire et intégrer

Les mainteneurs vérifient le comportement, les licences, les données privées et la documentation.
Les contrôles automatiques aident cette revue. Leur réussite seule ne suffit pas pour intégrer une modification.
Les protections de branche et droits réels doivent être vérifiés dans le dépôt ; cette page ne prouve pas leur activation.
Les clés de publication restent hors de Git.

## Versions et droits

La branche principale est `main`. Les branches de travail sont courtes, par exemple `feature/*` ou `docs/*`.
Les tags de préversion repèrent un état du code ; ils ne prouvent aucune signature cryptographique.
Une version signée suit la [liste de préparation](docs/release-checklist.md).
Les contributeurs gardent leurs droits selon la [procédure DCO](DCO.md).

## Respecter le bénévolat

Aucun délai de réponse n’est garanti.
Le [code de conduite](CODE_OF_CONDUCT.md) s’applique aux échanges.
Les [règles documentaires](docs/redaction/README.md) encadrent les modifications françaises et anglaises.
