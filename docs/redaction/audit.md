# Vérifier la révision documentaire

[Read the English review record](audit.en.md) · [Ouvrir le manuel](../manual/README.md)

## Périmètre de la revue

L'agent de documentation a révisé les pages actives et leurs traductions anglaises.
Cela couvre les README, l'installation, les tutoriels, les références, les explications et la gouvernance.
Les notes de version, formulaires GitHub et aides des outils font aussi partie de la revue.
Les [exceptions de conservation](exceptions.md) précisent le traitement des archives et des textes officiels.

Le [rapport par fichier](coverage.json) donne les pages présentes, leurs partenaires de langue et les avertissements automatiques.
La présence d'une traduction ne prouve pas sa qualité.

## Vérifications réalisées

- Révision éditoriale des pages par l'agent de documentation.
- Comparaison des commandes dans les deux langues.
- Contrôle hors ligne des liens et descriptions d'images.
- Validation des 28 fichiers DITA contre les grammaires officielles OASIS 1.3.
- Vérification des liens et des éléments réutilisés dans les sujets DITA.
- Tests de l'aide bilingue et des messages sans contenu privé.
- Contrôle de régénération des catalogues sans changer leurs sources officielles.

Le validateur DTD utilise le lecteur XML natif et refuse les ressources distantes.
DTD désigne une grammaire qui décrit les éléments XML autorisés.
Un premier essai avec lxml a rencontré une limite d'expansion des déclarations OASIS.
Il n'est pas présenté comme une validation réussie.

## Vérifications à terminer

| Essai | État |
| --- | --- |
| Procédure suivie par un lecteur débutant | À organiser avec une personne réelle. |
| Navigation réelle au clavier | Non réalisée ; le navigateur de test est bloqué par son profil déjà utilisé. |
| Contraste complet dans le navigateur | Non réalisé. |
| Lecture sur écran étroit | Non réalisée. |
| Lecture avec un lecteur d'écran | Non réalisée. |
| Vérification du dictionnaire STE | Non réalisée. |
| Vérification formelle ISO 26514 | Texte intégral non disponible. |
| Conformité PDF/UA | Non vérifiée ; aucune certification annoncée. |

## Refaire les contrôles

1. Ouvrez PowerShell dans le dossier du dépôt.
2. Exécutez `python scripts/check_documentation.py`.
3. Exécutez `python scripts/build_taxonomy.py --check`.
4. Exécutez `python scripts/validate_dita.py`.

Résultat attendu : aucun lien local manquant et aucune source DITA mal formée.
Sans grammaires, la dernière commande ne valide pas les DTD.

Pour une validation DTD, préparez les grammaires hors de Git :

```powershell
python scripts/fetch_dita_grammars.py --output '..\dita-grammars'
python scripts/validate_dita.py --grammars '..\dita-grammars\tech-content-grammars'
```

Le téléchargement est explicite et vérifié par SHA-256.
La validation suivante travaille avec les fichiers locaux.
PowerShell doit être disponible pour le contrôle DTD.

Lisez le [tutoriel de cette révision](review-tutorial.md) pour le parcours DITA vers LaTeX et PDF.
Les comptes finaux et les commits figurent dans [la feuille de route](../../ROADMAP.md).


## Résultats de livraison — 0.3.0a3

La revue couvre 126 fichiers Markdown, avec leurs paires et les exceptions de conservation.
Les commandes concordent dans 57 paires Markdown et 13 paires de sujets DITA.
La suite locale compte 85 tests : 83 réussis et 2 ignorés pour les permissions de liens symboliques.
Le PDF français compte 16 pages ; le PDF anglais en compte 15.
Chaque page a été rendue et revue visuellement.
Les 22 blocs de commandes de chaque langue sont présents dans le texte extrait.
La langue enregistrée dans chaque PDF correspond au manuel.
Les journaux finaux ne signalent aucun caractère manquant ni débordement.
Ces contrôles ne prouvent pas une conformité PDF/UA, WCAG, STE ou un niveau scolaire.


Les empreintes des sources texte utilisent UTF-8 et des fins de ligne LF. Les empreintes PDF vérifient les octets exacts. Cette règle corrige un échec Linux observé en CI.

Le test de réutilisation utilise maintenant un chemin résolu. Cela couvre les noms courts Windows du serveur CI.


Publication : [contrôles Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47181643010). La préversion 0.3.0a3 contient les deux manuels PDF et leurs sources LaTeX.
