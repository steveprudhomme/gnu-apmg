# GNU APMG — feuille de route / roadmap

[Manuel français](docs/manual/README.md) · [English manual](docs/manual/README.en.md)

## Lire l’état actuel / Read the current state

FR : GNU APMG est une préversion. Les propositions automatiques restent distinctes des décisions humaines.
EN: GNU APMG is a pre-release. Automatic suggestions stay separate from human decisions.

| Partie / Part | État vérifié / Checked state | Suite / Next work |
| --- | --- | --- |
| Inventaire / Inventory | Pilote de 200 copies, dont 100 HEIC / 200-copy pilot, including 100 HEIC | Élargir les cas testés / Broaden tested cases |
| Vision et lecture de texte / Vision and text reading | Premiers essais locaux / Initial local trials | Mesurer la qualité représentative / Measure representative quality |
| Taxonomie / Taxonomy | IPTC et Getty consultables / IPTC and Getty available | Garder les sources et licences traçables / Keep sources and licences traceable |
| Revue humaine / Human review | Huit décisions de mots-clés importées / Eight keyword decisions imported | Annoter la qualité des analyses séparément / Annotate analysis quality separately |
| Export XMP / XMP export | Sur nouvelles copies, avec annulation / On new copies, with rollback | Vérifier l’aller-retour digiKam / Check the digiKam round trip |
| Évaluation et recherche / Evaluation and search | 54 observations, trois photos, index textuel privé / 54 observations, three photos, private text index | Références humaines non remplies / Human references unfilled |
| Lieux / Places | Géocodage non implémenté / Reverse geocoding not implemented | Choisir un référentiel local / Choose a local dataset |
| Graphe et vecteurs / Graph and vectors | Non implémentés / Not implemented | Définir des essais avant développement / Define trials before development |
| Visages / Faces | Non implémentés / Not implemented | Consentement et protection requis / Consent and protection required |
| Publication signée / Signed release | Non réalisée / Not completed | Audit complet et signature / Full audit and signing |

## Jalon L — documentation claire / Clear documentation

OBJECTIVE : rendre l’aide utilisable dès le début du secondaire. / Make help usable from early secondary school.
GOAL : mêmes tâches dans les deux langues. / Same tasks in both languages.
OWNER : mainteneur, agent de documentation et agent intégrateur. / Maintainer, documentation agent and integrator.

| Étape / Step | Résultat vérifiable / Checkable result | État / Status |
| --- | --- | --- |
| L1 — inventorier / inventory | Pages et ressources classées / Pages and resources classified | En cours / In progress |
| L2 — règles durables / lasting rules | Guide FR/EN et consignes AGENTS / FR/EN guide and AGENTS rules | Rédigé / Written |
| L3 — révision déléguée / delegated review | README, guides, référence et gouvernance / READMEs, guides, reference and governance | En cours / In progress |
| L4 — aide des outils / tool help | Aide, erreurs et formulaires bilingues / Bilingual help, errors and forms | Tests ciblés réussis / Targeted tests passed |
| L5 — vérification / verification | Liens, paires de langues et limites consignés / Links, language pairs and limits recorded | En cours / In progress |
| L6 — livraison / delivery | Tutoriel illustré FR/EN, version, commits et CI / Illustrated FR/EN tutorial, version, commits and CI | En cours / In progress |
| L7 — DITA 1.3 | Cartes et sujets validés contre les DTD officielles / Maps and topics validated against official DTDs | Premier contrôle réussi sur 28 fichiers / Initial check passed on 28 files |

FR : le plan L a été commité dans `ac2eece`, avant les changements. Le complément DITA a été commité dans `b9e4387`.
EN: plan L was committed as `ac2eece` before changes. The DITA supplement was committed as `b9e4387`.

## Ce qui reste à vérifier / Checks still pending

- Essai de lecture avec un débutant. / Beginner reading trial.
- Navigation réelle au clavier. / Actual keyboard navigation.
- Contraste et lecture sur écran étroit. / Contrast and narrow-screen reading.
- Publication HTML ou PDF depuis DITA. / HTML or PDF publication from DITA.
- Vérification formelle ISO avec le texte intégral. / Formal ISO verification with the full text.

FR : aucune conformité intégrale WCAG, STE ou ISO n’est annoncée.
EN: full WCAG, STE or ISO conformity is not claimed.

## Consulter les preuves et l’historique / Read evidence and history

- [Bilan français de la révision](docs/redaction/audit.md).
- [English review record](docs/redaction/audit.en.md).
- [Historique complet avant cette révision](docs/archive/roadmap-before-language-review-20261203.md).
- [English guide to the historical record](docs/archive/roadmap-before-language-review-20261203.en.md).
- [Versions et changements / Versions and changes](CHANGELOG.md).


## L8 — PDF depuis LaTeX / PDF from LaTeX

FR : demande du mainteneur avant développement. Exporter les sujets DITA en sources LaTeX françaises et anglaises. Compiler avec un outil déjà installé. Vérifier chaque page rendue, les liens, les caractères et les commandes. Ne pas annoncer une conformité PDF/UA sans test dédié.

EN: maintainer request before development. Export DITA topics into French and English LaTeX sources. Compile with an existing tool. Check every rendered page, links, characters and commands. Do not claim PDF/UA compliance without a dedicated test.


## L9 — README à présentation graduée / Scaled-presentation README

FR : nouvelle grille du mainteneur avant révision. Les deux README doivent présenter mission, périmètre, gratuité, GPLv3, exemple, prérequis, démarrage, statut et liens de participation. Le premier écran vise une compréhension en 30 secondes. Ce délai reste un objectif tant qu’aucun lecteur n’a été chronométré.

EN: maintainer checklist before revision. Both READMEs must present mission, scope, no-cost use, GPLv3, an example, requirements, quick start, status and contribution links. The first screen targets understanding within 30 seconds. This remains a target until a reader trial is timed.
