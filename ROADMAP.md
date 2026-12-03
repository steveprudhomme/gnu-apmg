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
| L1 — inventorier / inventory | Pages et ressources classées / Pages and resources classified | Fait / Done |
| L2 — règles durables / lasting rules | Guide FR/EN et consignes AGENTS / FR/EN guide and AGENTS rules | Rédigé / Written |
| L3 — révision déléguée / delegated review | README, guides, référence et gouvernance / READMEs, guides, reference and governance | Révisé / Reviewed |
| L4 — aide des outils / tool help | Aide, erreurs et formulaires bilingues / Bilingual help, errors and forms | Tests ciblés réussis / Targeted tests passed |
| L5 — vérification / verification | Liens, paires de langues et limites consignés / Links, language pairs and limits recorded | Vérifié localement / Checked locally |
| L6 — livraison / delivery | Tutoriel illustré FR/EN, version, commits et CI / Illustrated FR/EN tutorial, version, commits and CI | Publié ; CI réussie / Published; CI passed |
| L7 — DITA 1.3 | Cartes et sujets validés contre les DTD officielles / Maps and topics validated against official DTDs | 28 fichiers validés ; faux sujet refusé / 28 validated files; invalid fixture rejected |

FR : le plan L a été commité dans `ac2eece`, avant les changements. Le complément DITA a été commité dans `b9e4387`.
EN: plan L was committed as `ac2eece` before changes. The DITA supplement was committed as `b9e4387`.

## Ce qui reste à vérifier / Checks still pending

- Essai de lecture avec un débutant. / Beginner reading trial.
- Navigation réelle au clavier. / Actual keyboard navigation.
- Contraste et lecture sur écran étroit. / Contrast and narrow-screen reading.
- Revue graphique du HTML publié depuis DITA. / Visual review of HTML published from DITA.
- Certification PDF/UA des PDF FOP. / PDF/UA certification of FOP PDFs.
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


## Bilan local L — 0.3.0a3 / Local delivery record

FR : deux agents documentaires ont révisé les pages et les README. Le contrôle couvre 126 fichiers Markdown, avec 57 paires de commandes concordantes. Aucun lien local cassé ni phrase longue signalée par le contrôleur. Les exceptions préservent les licences, archives et données officielles. Les 28 fichiers DITA sont valides contre les DTD OASIS 1.3 ; les commandes concordent dans 13 paires de sujets. Un faux sujet invalide est bien refusé.

EN: two documentation agents revised pages and READMEs. Checks cover 126 Markdown files and 57 matching command pairs. No broken local link or long-sentence candidate is reported. Exceptions preserve licences, archives and official data. All 28 DITA files pass OASIS 1.3 DTD validation; commands match in 13 topic pairs. An invalid synthetic topic is correctly refused.

FR : PDF français de 16 pages et anglais de 15 pages, compilés depuis LaTeX avec XeLaTeX existant. Chaque page rendue a été inspectée. Les 22 blocs de commandes de chaque langue sont présents. Sources et PDF sont liés par un manifeste d’empreintes. Aucun débordement ni caractère manquant n’est signalé dans les journaux finaux. Les PDF ne sont pas certifiés PDF/UA.

EN: French PDF, 16 pages; English PDF, 15 pages; compiled from LaTeX with existing XeLaTeX. Every rendered page was inspected. All 22 command blocks per language are present. A hash manifest connects sources and PDFs. Final logs report no overflow or missing glyph. The PDFs are not PDF/UA-certified.

FR : 85 tests locaux, 83 réussis et 2 ignorés pour permissions de liens symboliques. Revue DOM bilingue testée sur données fictives. Navigateur graphique bloqué par un profil déjà utilisé ; clavier, contraste complet, écran étroit et essai débutant restent ouverts. Aucun contenu privé ajouté. Publication effectuée ; CI Windows et Linux réussie.

EN: 85 local tests, 83 passed and 2 skipped for symbolic-link permissions. Bilingual review DOM tested with synthetic data. Browser blocked by an already-used profile; keyboard, full contrast, narrow-screen and beginner trials remain open. No private content added. Published; Windows and Linux CI passed.


FR : correction de compatibilité des empreintes texte après échec de la CI Linux. Les sources sont normalisées en UTF-8/LF ; les PDF restent vérifiés octet par octet. Un test de régression couvre cette distinction.

EN: source-text hash compatibility fixed after Linux CI failed. Text uses UTF-8/LF normalization; PDFs remain byte-exact. A regression test covers this distinction.


## Publication 0.3.0a3 / Publication 0.3.0a3

FR : [contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47181643010). Les deux PDF et leurs sources LaTeX sont publiés dans Git. Le tag de préversion v0.3.0a3 repère cette livraison. Il ne constitue pas une signature GnuPG ni une certification.

EN: [Windows and Linux GitHub checks passed](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47181643010). Both PDFs and their LaTeX sources are published in Git. Pre-release tag v0.3.0a3 identifies this delivery. It is not a GnuPG signature or certification.


## Jalon P — publication DITA en quatre formats / Four-format DITA publication

Plan préalable du 3 décembre 2026. OWNER : agent de documentation et intégrateur. OBJECTIVE : publier depuis DITA 1.3 sans LaTeX. GOAL : une commande pour les deux langues et quatre formats.

| ID | Sous-étape / Step | Résultat vérifiable / Checkable result | État / Status |
| --- | --- | --- | --- |
| P1 | Inventorier et préserver / Inventory and preserve | Comparer LaTeX/DITA, illustrations et références ; garder le contenu utile / Compare LaTeX/DITA and retain useful content | Fait / Done |
| P2 | Préparer les outils / Prepare tools | DITA-OT PDF2 avec FOP, HTML5, Texinfo, générateur roff et lecteurs réels / DITA-OT PDF2/FOP, HTML5, Texinfo, roff generator and real readers | Fait / Done |
| P3 | Compléter les sources DITA / Complete DITA sources | Carte par langue ; commandes publiques avec syntaxe/options/exemples ; illustration et description terminal / Map per language; public command reference and terminal-readable illustrations | Fait / Done |
| P4 | Commande unique / Single command | Conserver Build-ManualPdf.ps1 comme entrée compatible ; nouveau dossier, quatre sorties, code non nul si incomplet / Retain compatible entry, fresh output, four formats, fail on incomplete generation | Fait / Done |
| P5 | Vérifier les sorties / Verify outputs | DTD officielle séparée ; PDF, HTML hors ligne, lecteur man et Info ; déclarer chaque limite / Separate DTD check; PDF, offline HTML, man and Info readers; record limits | Fait / Done |
| P6 | Retirer LaTeX après vérification / Retire LaTeX after verification | Retirer seulement la chaîne du manuel ; préserver les usages étrangers au manuel et l’historique / Remove only the manual pipeline; preserve unrelated uses and history | Fait / Done |
| P7 | Documenter et publier / Document and publish | FR/EN, tutoriel illustré, prérequis, chemins, tableau des preuves, version et commits / FR/EN, illustrated tutorial, requirements, paths, evidence table, version and commits | Publié ; CI réussie / Published; CI passed |

FR : les sorties finales seront reconstruites depuis les cartes DITA. Le Texinfo est un intermédiaire généré, pas une nouvelle source éditoriale. Aucun lecteur, générateur ou contrôle indisponible ne sera annoncé comme réussi. La nouvelle instruction du mainteneur remplace la règle précédente imposant LaTeX au manuel.

EN: final outputs will be rebuilt from DITA maps. Texinfo is a generated intermediate, not another editorial source. Unavailable readers, generators or checks will not be reported as passed. The maintainer’s new instruction supersedes the earlier LaTeX requirement for the manual.


### P8 — ressources de présentation / Presentation resources

FR : l’inspection HTML révèle deux feuilles de style DITA-OT par langue. Avant de les redistribuer, préserver leur licence et leurs notices. Ajouter leurs chemins au manifeste. Distinguer ces ressources des outils installés séparément. Vérifier les notices et reconstruire les sorties.

EN: HTML inspection found two DITA-OT style sheets per language. Before redistribution, preserve their licence and notices. Add their paths to the manifest. Distinguish these resources from separately installed tools. Check notices and rebuild outputs.


### Bilan local P — 0.4.0a1 / Local P record

FR : plan initial commité dans `9f4d41d` ; attribution des styles planifiée dans `42efcac`. Manuel DITA en quatre formats, sans LaTeX. Les 32 sources passent la DTD officielle. Les PDF de 32 et 31 pages ont été rendus et inspectés. Chaque langue fournit 16 pages HTML et 43 pages man. Menus Info et liens HTML suivis dans Emacs. Pages man ouvertes avec man ; aucun avertissement groff. Les 98 tests donnent 96 succès et deux omissions de liens symboliques.

EN: initial plan committed as `9f4d41d`; style-sheet attribution planned as `42efcac`. Four-format DITA manual without LaTeX. All 32 sources pass the official DTD. The 32-page and 31-page PDFs were rendered and inspected. Each language has 16 HTML pages and 43 man pages. Info menus and HTML links followed in Emacs. Man pages opened with man; no groff warnings. The 98 tests give 96 passes and two symbolic-link skips.

FR : les règles de rédaction choisies restent actives. Le [bilan](docs/redaction/audit.md) et ses [preuves](docs/redaction/publication-results.json) précisent les contrôles réels et leurs limites. Les essais débutants et la revue graphique complète restent ouverts.

EN: the agreed writing rules remain active. The [review record](docs/redaction/audit.en.md) and its [evidence](docs/redaction/publication-results.json) state actual checks and limits. Beginner trials and complete graphical review remain open.


FR : livraison 0.4.0a1 publiée. [Contrôles Windows, Linux et publication DITA réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47196522306). Tag : `v0.4.0a1`.

EN: 0.4.0a1 published. [Windows, Linux and DITA publication checks passed](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47196522306). Tag: `v0.4.0a1`.


## Jalon R — README à présentation graduée / Scaled-presentation README

FR : nouvelle confirmation de la grille du mainteneur avant révision. Confier les README français et anglais à l’agent documentaire. Garder les règles de langage clair et les commandes réelles.

EN: renewed maintainer checklist before revision. Delegate French and English READMEs to the documentation agent. Preserve plain-language rules and actual commands.

| ID | Sous-étape / Step | Résultat attendu / Expected result |
| --- | --- | --- |
| R1 | Examiner / Inspect | Vérifier les sept rubriques et les liens actuels / Check seven sections and current links |
| R2 | Réviser FR/EN / Revise FR/EN | Mission, périmètre, GPL, aperçu, fonctions, prérequis, démarrage, statut et participation / Mission, scope, GPL, preview, features, requirements, startup, status and participation |
| R3 | Pérenniser / Preserve | Grille durable et tutoriel illustré bilingue / Lasting checklist and illustrated bilingual tutorial |
| R4 | Vérifier et publier / Check and publish | Exemples réels, parité, liens, limites honnêtes et commits distincts / Actual examples, parity, links, honest limits and separate commits |

FR : les 30 secondes restent une cible sans essai chronométré. Ne pas inventer un minimum matériel, une capture ou un canal de communication. Les sources DITA et les PDF ne changent pas pour cette révision de la porte d’entrée.

EN: 30 seconds remains a target without a timed trial. Do not invent hardware minimums, screenshots or communication channels. DITA sources and PDFs are unchanged for this entry-page revision.


### Bilan R / R record

FR : R1 à R4 réalisés. Plan préalable : `81bf038`. Agent documentaire : deux README révisés. Grille à sept rubriques durable, tutoriel illustré FR/EN et liens vers les manuels publiés. Commandes réelles vérifiées avec Python 3.13.6. Les contrôles de parité et de liens réussissent. La compréhension en 30 secondes reste un objectif non mesuré. Version du programme inchangée : révision documentaire versionnée par commits.

EN: R1 through R4 completed. Prior plan: `81bf038`. Documentation agent: both READMEs revised. Lasting seven-section checklist, illustrated FR/EN tutorial and links to published manuals. Actual commands checked with Python 3.13.6. Parity and link checks pass. Understanding within 30 seconds remains unmeasured. Program version unchanged: documentation revision tracked through commits.
