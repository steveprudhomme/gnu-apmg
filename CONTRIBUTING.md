# Contribuer à GNU APMG

[English](CONTRIBUTING.en.md)

Vous pouvez améliorer le code, les tests, les guides ou les traductions.
Une Pull Request (PR) est une proposition de modification à relire avant intégration.

## Préparer une contribution

1. Choisissez une tâche dans les [demandes du projet](https://github.com/steveprudhomme/gnu-apmg/issues).

   Résultat attendu : un besoin précis, sans doublon connu.

2. Décrivez le résultat attendu dans cette demande.

   Résultat attendu : le périmètre est compréhensible avant le travail.

3. Préparez une modification limitée sur une branche de travail.

   Résultat attendu : les différences sont faciles à relire.

4. Vérifiez la modification avec des données fictives.

   Résultat attendu : les contrôles utiles passent, ou leurs limites sont expliquées.

5. Ajoutez l’attestation DCO à chaque commit de contribution.

   Résultat attendu : la ligne `Signed-off-by` correspond à une identité que vous acceptez de publier.

6. Ouvrez une PR vers `main`.

   Résultat attendu : objectif, changements, contrôles et effets sur les données privées sont décrits.

7. Répondez aux commentaires de revue.

   Résultat attendu : les points ouverts ont une réponse, sans pression sur les bénévoles.

Le Developer Certificate of Origin (DCO) atteste votre droit de proposer la contribution.
Consultez la [procédure DCO](DCO.md) avant `git commit -s`.
Une signature cryptographique ne remplace pas cette attestation.

## Vérifier le projet

Depuis la racine, utilisez les commandes existantes :

```powershell
py -m unittest discover -s tests -p 'test_*.py'
py scripts/check_repository.py
py scripts/generate_notice.py --check
py scripts/build_taxonomy.py --check
```

Les tests utilisent des données fictives. ExifTool réel et certaines dépendances optionnelles peuvent être absents.
Signalez les tests ignorés ; un contrôle réussi ne prouve pas la qualité sur les photos privées.

## Rédiger et traduire

Les versions française et anglaise changent ensemble.
Gardez les mêmes commandes, chemins fictifs, unités et résultats dans les deux langues.
Les [règles de rédaction](docs/redaction/README.md) précisent les cibles de langage clair.
Les [exceptions](docs/redaction/exceptions.md) protègent licences, archives et libellés officiels.
Une étape numérotée contient une action et un résultat vérifiable.

## Protéger les droits et les données

Les photos, coordonnées, identités, secrets, modèles binaires et sorties privées restent hors de Git.
Les ajouts tiers exigent une source, une licence connue et leurs notices.
Le DCO ne transfère pas les droits d’auteur et n’autorise pas un changement unilatéral de licence.
Les mainteneurs relisent les tests, licences, données et guides avant intégration.
Les contrôles automatiques ne remplacent pas cette revue.
