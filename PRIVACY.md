# Confidentialité des photos et des résultats

[English](PRIVACY.en.md)

Les analyses sont conçues pour fonctionner sur votre ordinateur.
Les modèles nécessaires peuvent être téléchargés pendant l’installation.
Un logiciel de synchronisation peut transférer un dossier indépendamment de GNU APMG.

## Données à garder privées

- Photos originales, copies et aperçus.
- Chemins, dates et coordonnées GPS, c’est-à-dire la position enregistrée avec une photo.
- Texte reconnu, descriptions et propositions de mots-clés.
- Bases SQLite, fichiers JSONL, pages de revue et d’évaluation.
- Références humaines, décisions, index de recherche et journaux d’export.

Une empreinte SHA-256 identifie le contenu d’un fichier ; elle ne rend pas toutes les données anonymes.
Un dérivé sans métadonnées peut toujours montrer une personne ou du texte privé.
Une copie d’export garde les métadonnées intégrées de sa source.

## Règles d’usage

Gardez les sorties hors des photos et de tout dépôt Git.
Utilisez des copies pour les essais d’export et une sauvegarde indépendante pour les originaux.
Ne publiez que des données fictives ou des bilans agrégés sans identifiant privé.
Les droits et le consentement des personnes photographiées doivent être examinés selon l’usage.

La reconnaissance faciale et le géocodage ne sont pas implémentés.
Aucune identité, adresse ou caractéristique sensible ne doit être déduite comme un fait certain.
La suppression d’une base ne supprime pas ses copies, exports ou sauvegardes.

Cette politique n’est pas une certification réglementaire.
Consultez la [sécurité](SECURITY.md), le [pilote privé](docs/validation/pilot-runbook.md) et le [guide d’export](docs/tutorial/export-xmp.md).
