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

Lisez le [tutoriel de cette révision](review-tutorial.md) pour publier les quatre formats depuis DITA.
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


## Bilan de migration — 0.4.0a1

Les règles bilingues de langage clair restent applicables au manuel, aux guides et aux README.
Les 32 sources DITA passent la grammaire officielle OASIS 1.3.
Le contrôle XML bien formé est enregistré séparément de cette validation DTD.
Les sujets conservent les procédures, exemples, tableaux, références et descriptions des images.
Deux illustrations DITA remplacent les ajouts de l’ancien exportateur.
Les images réutilisées par `conref` gardent leur description dans Info et man.
Les anciennes sources LaTeX et leur exportateur ont été retirés après vérification du PDF FOP.

La suite locale compte 98 tests : 96 réussis et deux ignorés pour les liens symboliques.
ExifTool 13.63 a été testé sur des images fictives.
La commande retourne le code 1 quand le dossier de sortie existe déjà.
Le manifeste précédent reste inchangé.

Le dossier local vérifié est `../publication-manuels/0.4.0a1-final-checked/`, depuis la racine du dépôt.
Les chemins ci-dessous partent de ce dossier.

| Langue | Format | Chemin | Génération et vérifications réelles |
| --- | --- | --- | --- |
| FR | PDF | `fr-CA/pdf/gnu-apmg-manual-fr.pdf` | FOP 2.11 ; 32 pages rendues et inspectées ; accents, illustration page 4, signets et 40 liens internes vérifiés. |
| FR | HTML5 | `fr-CA/html5/index.html` | 16 pages accessibles ; ressources locales ; entrée et lien suivis dans EWW. |
| FR | man | `fr-CA/man/*.1` | 43 pages rendues avec groff et ouvertes avec man ; aucun avertissement. |
| FR | Info | `fr-CA/info/gnu-apmg-fr.info` | Emacs Info : Top, menu vers overview, renvoi vers inventory. |
| EN | PDF | `en-CA/pdf/gnu-apmg-manual-en.pdf` | FOP 2.11 ; 31 pages rendues et inspectées ; illustration page 4, signets et 40 liens internes vérifiés. |
| EN | HTML5 | `en-CA/html5/index.html` | 16 pages accessibles ; ressources locales ; entrée et lien suivis dans EWW. |
| EN | man | `en-CA/man/*.1` | 43 pages rendues avec groff et ouvertes avec man ; aucun avertissement. |
| EN | Info | `en-CA/info/gnu-apmg-en.info` | Emacs Info : Top, menu vers overview, renvoi vers inventory. |

Le Texinfo intermédiaire est `info/gnu-apmg.texi` dans chaque langue.
L’[archive publique des huit sorties](../../output/manual/gnu-apmg-manuals-0.4.0a1.zip) contient les licences et les notices.
Les journaux et caches locaux sont exclus.
Les [preuves structurées](publication-results.json) distinguent les générateurs et les lecteurs.

Poppler signale deux polices de substitution indisponibles : Symbol et ArialUnicode.
La revue des pages rendues n’a montré aucun caractère manquant.
Le navigateur graphique reste indisponible ; EWW vérifie uniquement la lecture textuelle et les liens.
Les clics dans un lecteur PDF graphique n’ont pas été testés.
Les essais débutants, clavier, contraste, écran étroit et lecteur d’écran restent ouverts.
Aucune conformité complète WCAG, STE, ISO ou PDF/UA n’est annoncée.

Premier contrôle GitHub : tests Windows et Linux, puis génération des huit sorties réussis.
Le transfert a refusé un chemin relatif. La configuration utilise maintenant un chemin temporaire absolu.

Confirmation : [tests Windows, Linux et reconstruction des huit sorties réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47196522306).
Les commits `513efd8` et `091193d` séparent la migration et les preuves locales.
Le commit `3653909` corrige le transfert des résultats. La version est repérée par `v0.4.0a1`.


## Révision des README — grille à sept rubriques

L’agent documentaire a révisé `README.md` et `README.en.md` selon la nouvelle confirmation du mainteneur.
La mission, la licence, le périmètre, l’aperçu, les fonctions, les prérequis et le démarrage sont présents.
Le statut, les limites et les liens de participation complètent la porte d’entrée.
Les liens vers les manuels publiés remplacent l’ancienne indication de sorties hors Git.
La grille durable et le tutoriel illustré ont été mis à jour dans les deux langues.

Les commandes exactes du README ont été exécutées : Python 3.13.6, GNU APMG 0.4.0a1 et aide scan/report.
Les exemples français et anglais concordent.
Le contrôle automatique des liens et des traductions réussit, sans phrase longue candidate.
Le nouveau SVG est un schéma explicatif ; son XML est bien formé.
Aucun essai chronométré, débutant ou graphique supplémentaire n’est revendiqué.
Le programme, les sources DITA et les manuels générés restent inchangés.
