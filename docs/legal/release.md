# Préparer une publication signée

[English](release.en.md)

Aucune version de production signée n’est disponible.
Les tags de développement 0.3.0a1 et 0.3.0a2 repèrent du code ; ils ne prouvent pas une signature GnuPG.
GnuPG est un outil de signature cryptographique.

## Conditions préalables

Les [contrôles de publication](../release-checklist.md) doivent être documentés avant toute distribution.
Ils couvrent tests, données privées, licences, composants inclus et source correspondante.
Une protection de branche ou une revue n’est pas prouvée par sa mention dans un guide.

## Procédure de publication

1. Choisissez la version à publier après revue.

   Résultat attendu : version du paquet, code et journal des changements concordent.

2. Créez les archives à partir du tag retenu.

   Résultat attendu : chaque archive correspond au même état du code.

3. Calculez les empreintes SHA-256 des archives.

   Résultat attendu : chaque fichier possède une empreinte publiée.

4. Signez les archives et le relevé d’empreintes avec la clé prévue.

   Résultat attendu : les signatures détachées sont disponibles.

5. Vérifiez les signatures depuis un environnement indépendant.

   Résultat attendu : la clé et les fichiers correspondent aux valeurs attendues.

6. Publiez les preuves et les instructions d’installation.

   Résultat attendu : une personne peut vérifier la version, les archives, les licences et leur provenance.

Les commandes exactes seront fixées pour la version et l’environnement de publication choisis.
Cette page n’exécute aucune publication. Les anciennes commandes pour `photosemantique-0.1.0` étaient des exemples de conception.
MD5 et SHA-1 ne remplacent pas les contrôles SHA-256 et les signatures prévus.
Consultez les [licences](licenses.md) et la [feuille de route](../../ROADMAP.md).
