# Réviser une page et produire le manuel

[Read the English review tutorial](review-tutorial.en.md) · [Ouvrir les règles de rédaction](README.md)

## Comprendre le parcours

![Deux langues alimentent DITA, puis PDF, HTML5, man et Info. Les contrôles suivent la publication.](../images/documentation-paths.svg)

Le schéma sépare la rédaction et les vérifications.
Les sujets DITA organisent le manuel.
DITA-OT et Apache FOP composent le PDF. Texinfo et roff portent les publications textuelles.
Les guides Markdown restent lisibles dans GitHub.
Ces sources sont maintenues ensemble ; aucune conversion automatique depuis Markdown n'est annoncée.

## Réviser une page active

1. Ouvrez les deux versions de la page.

   Résultat attendu : les deux versions sont disponibles pour comparaison.

2. Écrivez la tâche du lecteur dans le titre.

   Résultat attendu : le titre annonce une tâche.

3. Définissez les termes techniques nécessaires.

   Résultat attendu : les termes nécessaires ont une explication.

4. Donnez une action par étape.

   Résultat attendu : chaque étape demande une seule action.

5. Indiquez le résultat attendu.

   Résultat attendu : le lecteur peut reconnaître la réussite.

6. Comparez les commandes et les unités dans les deux langues.

   Résultat attendu : les exemples et les unités correspondent.

7. Décrivez l'information utile des images.

   Résultat attendu : le sens des images reste disponible en texte.

8. Exécutez `python scripts/check_documentation.py`.

   Résultat attendu : le rapport indique les erreurs et les avertissements.


Résultat attendu : aucune traduction absente et aucun lien local cassé.
Un avertissement de phrase longue demande une relecture, pas une suppression automatique.

## Réviser un README

1. Présentez la mission en une ou deux phrases.

   Résultat attendu : la mission est visible en premier.

2. Mentionnez la gratuité, le caractère libre et la licence.

   Résultat attendu : le coût et la licence sont explicites.

3. Donnez un exemple de sortie clairement identifié.

   Résultat attendu : une sortie fictive est reconnaissable.

4. Distinguez les fonctions disponibles des fonctions prévues.

   Résultat attendu : les fonctions prévues sont étiquetées.

5. Indiquez les prérequis et le statut de développement.

   Résultat attendu : le lecteur connaît les prérequis et le statut.

6. Ajoutez un démarrage rapide vérifiable.

   Résultat attendu : le premier essai a un résultat observable.

7. Liez les guides et les moyens de contribuer.

   Résultat attendu : les liens de participation sont présents.


Résultat attendu : le lecteur trouve rapidement si le projet répond à son besoin.
L'objectif de 30 secondes n'est pas une mesure réalisée.

## Vérifier les sources DITA

DITA est un format de documentation par sujets.
Une carte organise les sujets français et anglais.
Une tâche contient des actions et leurs résultats vérifiables.
Une référence décrit les options.
Une explication décrit les raisons d'un choix.

1. Modifiez les sujets correspondants dans `docs/dita/fr-CA/` et `docs/dita/en-CA/`.

   Résultat attendu : les deux sujets décrivent le même comportement.

2. Exécutez `python scripts/validate_dita.py`.

   Résultat attendu : les liens et les exemples bilingues sont vérifiés.

3. Exécutez la validation DTD avec les [grammaires locales préparées](audit.md#refaire-les-contrôles).

   Résultat attendu : le résultat de validation DTD est disponible.


Résultat attendu : les liens, les réutilisations et les structures DITA sont valides.
La validation ne juge pas la clarté de vos explications.


## Comprendre les outils de publication

| Terme | Sens |
| --- | --- |
| SVG | Image décrite par des formes et du texte, sans photo nécessaire. |
| DTD | Grammaire qui précise les éléments XML autorisés. |
| DITA-OT | Outil qui transforme les sujets DITA en publications. |
| Apache FOP | Outil qui compose les pages PDF. |
| Texinfo | Format de source compilé vers le manuel GNU Info. |
| roff | Format de texte composé pour les pages man du terminal. |

## Choisir où modifier le contenu

| Changement | Source |
| --- | --- |
| Tâche, résultat, explication ou lien | Sujet dans `docs/dita/fr-CA/` et son partenaire `en-CA/` |
| Ordre de lecture ou nouvelle tâche | Les deux cartes `docs/dita/manual.*.ditamap` |
| Commande, option ou exemple | Section stable dans les deux `commands.dita` |
| Consigne réutilisée | Élément cible du `conref`, par exemple `privacy/private-output` |
| Illustration et description | SVG dans `docs/dita/images/`, texte alternatif et paragraphe dans le sujet |
| Conversion textuelle | `scripts/dita_text_formats.py` et ses tests |
| Présentation ou guide GitHub | Les deux pages Markdown correspondantes |

Les contenus éditoriaux du manuel restent dans DITA.
Les publications générées ne sont pas des sources à corriger.
Le pipeline et sa légende, autrefois ajoutés par l’exportateur LaTeX, sont dans `overview.dita`.

## Illustrer une procédure

1. Créez un SVG avec des données fictives.

   Résultat attendu : aucune donnée privée ne figure dans le SVG.

2. Ajoutez un élément `fig` dans le sujet DITA.

   Résultat attendu : le sujet contient un emplacement de figure.

3. Donnez un titre à la figure.

   Résultat attendu : la figure annonce son contenu.

4. Ajoutez une image avec un élément `alt` utile.

   Résultat attendu : le sens essentiel reste disponible sans image.

5. Décrivez l’information essentielle dans un paragraphe adjacent.

   Résultat attendu : le parcours est expliqué en texte.

6. Traduisez le texte alternatif et le paragraphe.

   Résultat attendu : les deux langues décrivent la même information.


Résultat attendu : la procédure reste compréhensible sans afficher l’image.
`review.dita#review/review-procedure` montre un exemple de revue fictive.
Son paragraphe explique que seul l’import enregistre les décisions.
Les liens et les textes essentiels sont conservés dans Texinfo et roff.

## Construire les quatre formats

Les commandes et chemins suivants constituent le contrat de migration 0.4.0a1.
L’intégrateur vérifie l’exécution réelle avant publication.
Le nom historique `Build-ManualPdf.ps1` reste l’entrée des quatre formats.

Prérequis : Python 3.12 ou plus, DITA-OT 4.4.2, Java 17 ou plus et GNU Texinfo.
La transformation PDF2 utilise Apache FOP ; HTML5 utilise la transformation DITA-OT correspondante.
GNU Texinfo compile `.texi` en `.info` avec `makeinfo` ou `texi2any --info`.
Aucun outil LaTeX n’est nécessaire.
Sur Windows, Java, DITA-OT et Texinfo peuvent fonctionner dans Ubuntu avec WSL.
WSL permet d’exécuter des outils Linux sur Windows.
Les emplacements locaux sont découverts ou fournis dans une configuration JSON hors Git.
Les lecteurs Info et man, avec groff, servent aux contrôles distincts.

1. Ouvrez PowerShell à la racine du dépôt.

   Résultat attendu : le dossier courant contient les scripts du projet.

2. Exécutez la publication :

   Résultat attendu : les sorties ou un diagnostic sont disponibles.


```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1-final-checked'
```

3. Ouvrez le dossier `../publication-manuels/0.4.0a1-final-checked/` depuis la racine du dépôt.

   Résultat attendu : le dossier de version est accessible.

4. Examinez les sorties de chaque langue.

   Résultat attendu : les quatre formats sont repérables pour chaque langue.


Résultat attendu : `fr-CA/{pdf,html5,man,info}` et `en-CA/{pdf,html5,man,info}`.
Les sources Texinfo sont conservées dans `info/gnu-apmg.texi`.
Les pages man ont des noms ASCII stables, comme `gnu-apmg-phase2-prepare.1`.
Les fichiers `gnu-apmg-fr.info` et `gnu-apmg-en.info` sont compilés par Texinfo ; ils ne sont jamais rédigés à la main.

Pour isoler la conversion textuelle française :

```powershell
python scripts/dita_text_formats.py --source docs/dita --map manual.fr-CA.ditamap --output '..\publication-manuels\0.4.0a1-final-checked\fr-CA' --version 0.4.0a1
```

Cette commande produit `.texi` et `.1` ; la compilation Info appartient au publicateur.
L’API retourne `{'texi': Path, 'man_pages': list[Path]}`.
Son paramètre `output` désigne un dossier de langue.
Un chemin de carte relatif est résolu depuis `dita_root`.

## Vérifier les publications

1. Exécutez les tests du générateur.

   Résultat attendu : les tests donnent un succès ou un échec explicite.


```powershell
python -m unittest discover -s tests -p test_dita_text_formats.py
```

2. Vérifiez les caractères, figures, tableaux et commandes dans le PDF FOP.

   Résultat attendu : les éléments lisibles et les défauts observés sont notés.

3. Suivez les liens locaux depuis l’entrée HTML5.

   Résultat attendu : les pages attendues sont accessibles.

4. Ouvrez une page de chaque famille de commandes avec man.

   Résultat attendu : les commandes attendues sont lisibles.

5. Parcourez les menus et les renvois dans GNU Info.

   Résultat attendu : les menus et les renvois sont observés.

6. Notez chaque contrôle réellement observé dans le bilan.

   Résultat attendu : le bilan distingue les faits des essais non réalisés.


Résultat attendu : chaque format est lisible et les liens conduisent aux contenus attendus.
Ces étapes décrivent des contrôles à effectuer ; elles n’annoncent pas leur réussite.
Le retrait des anciennes sources et de l’exportateur LaTeX suit la vérification du PDF FOP.
La validation DTD ne prouve ni accessibilité, ni conformité PDF/UA, ni compréhension par un débutant.

## Garder une preuve honnête

1. Notez les contrôles réellement réalisés dans le [bilan](audit.md).

   Résultat attendu : le bilan décrit les observations réelles.

2. Laissez ouverts les essais non réalisés.

   Résultat attendu : les contrôles manquants restent visibles.

3. Enregistrez les changements dans un commit distinct.

   Résultat attendu : le changement documentaire peut être relu séparément.


Résultat attendu : le prochain lecteur distingue faits, objectifs et limites.


## Vérifications et archive de publication

Le contrôle des lecteurs utilise Emacs, man, groff et la bibliothèque Python `pypdf`.
Il est séparé de la commande de construction.
Ces outils servent à la vérification ; ils ne sont pas nécessaires pour lire les PDF.

```powershell
python scripts/check_manual_readers.py '..\publication-manuels\0.4.0a1-final-checked' --emacs 'C:\Program Files\Emacs\emacs-30.2\bin\emacs.exe' --wsl-distro Ubuntu
```

Résultat attendu : `verification.json` consigne les liens PDF et les vrais parcours des lecteurs.
La revue visuelle des pages PDF reste une étape humaine séparée.
Le contrôle HTML utilise le navigateur textuel EWW d’Emacs.
Il ne vérifie pas le contraste ni l’affichage sur écran étroit.

Pour préparer les fichiers publics après vérification :

```powershell
python scripts/manual_artifacts.py --publication '..\publication-manuels\0.4.0a1-final-checked' --write
```

Résultat attendu : `output/manual/gnu-apmg-manuals-0.4.0a1.zip` contient les huit sorties et les notices.
Les PDF sont aussi copiés dans `output/pdf/`.
Les journaux, caches et dossiers de travail restent hors de cette archive.
Les styles HTML conservent leur licence Apache-2.0 et leurs notices d’origine.


## Réviser la porte d’entrée du projet

![Comprendre la mission et la licence, voir un résultat, puis choisir un premier essai et les guides.](../images/readme-reading-path.svg)

Ce schéma montre un ordre de lecture ; il ne représente pas une interface testée.
La révision suit la grille du mainteneur, confiée à l’agent documentaire.

1. Vérifiez le nom, la mission et le périmètre en haut du README.

   Résultat attendu : le lecteur comprend l’usage et les limites du logiciel.

2. Vérifiez la gratuité et le lien vers la licence exacte.

   Résultat attendu : `COPYING` est accessible dès l’en-tête.

3. Comparez l’exemple avec la sortie réelle du logiciel.

   Résultat attendu : `GNU APMG 0.4.0a1` correspond à la commande de version vérifiée.

4. Distinguez les fonctions actuelles, expérimentales et prévues.

   Résultat attendu : aucune fonction future ne semble déjà disponible.

5. Vérifiez les prérequis et le lien vers l’installation.

   Résultat attendu : le lecteur peut préparer son premier essai sans minimum matériel inventé.

6. Vérifiez le statut, les limites et les liens de participation.

   Résultat attendu : les liens conduisent aux documents et aux canaux existants.

7. Comparez le README français avec le README anglais.

   Résultat attendu : mêmes commandes, version et résultats attendus.

Le bilan et les contrôles de liens documentent cette révision.
Le temps de compréhension de 30 secondes reste à mesurer avec un lecteur débutant.
Cette modification documentaire ne change ni le programme ni les sources du manuel DITA.
