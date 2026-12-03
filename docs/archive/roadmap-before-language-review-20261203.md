# GNU APMG — feuille de route

Nom complet : GNU Automatic Picture Metadata generator. Ancien nom : PhotoSémantique. Dépôt public créé : `steveprudhomme/gnu-apmg`. Les commits documentaires initiaux ont été publiés sur main.

État courant au 3 décembre 2026 : Phase 1 validée sur 200 copies ; Phase 2 expérimentale, revue et export XMP sur copies disponibles ; évaluation et recherche locale ajoutées en 0.3.0a2. Les résultats plus anciens ci-dessous sont historiques. / Current state: validated 200-copy Phase 1 pilot, experimental Phase 2, human review and copy-only XMP export; evaluation and local search added in 0.3.0a2. Earlier entries below are historical.

## 0. Reprendre le projet avant toute modification du code

- [x] Examiner le dossier Windows de développement : vide à la première inspection.
- [x] Examiner le second dossier de travail OneDrive : vide à la première inspection.
- [x] Consulter la conversation référencée : cinq échanges accessibles, aucune pièce jointe et aucun curseur vers les échanges antérieurs.
- [x] Interroger GitHub : réponse 404 pour steveprudhomme/photosemantique. L'absence du dépôt ne peut pas être distinguée d'un défaut d'accès.
- [x] Vérifier les outils : Git 2.50.1, GitHub CLI 2.103.3, Python 3.13.6.
- [x] Vérifier l'authentification locale GitHub : jeton signalé invalide, sans lecture ni copie de sa valeur.
- [x] Rechercher les sources dans les deux espaces de travail et les archives à la racine de Téléchargements : aucun livrable correspondant trouvé. La recherche récursive générale dans Téléchargements a été interrompue ; elle ne constitue pas un inventaire complet du PC.
- [x] Créer et vérifier le commit documentaire distinct contenant cette feuille de route avant tout changement du code : `84cc913`.

## 1. Récupérer et contrôler les livrables

- [ ] Obtenir l'archive source Phase 1 et, si disponible, photosemantique-phase1-v0.2.0a1-history.bundle, ou leur emplacement exact.
- [ ] Inspecter la liste des fichiers de l'archive avant extraction ; refuser les chemins sortant du dossier cible.
- [ ] Vérifier le bundle avec git bundle verify dans un dépôt temporaire ; examiner les branches, les commits et les fichiers suivis.
- [ ] Restaurer l'historique récupéré en préservant le présent commit documentaire.
- [ ] Lire les instructions du projet et le cahier des charges ; relever l'architecture, les dépendances et les critères d'acceptation réels.
- [ ] Détailler ici les sous-étapes fonctionnelles confirmées, puis effectuer un nouveau commit documentaire avant de coder.

## 2. Développer et tester la Phase 1

Le contenu fonctionnel de cette phase n'est pas présent dans les échanges récupérés. Ne pas reconstruire arbitrairement les exigences à partir du seul nom du projet.

- [ ] Installer les dépendances déclarées dans un environnement local isolé.
- [ ] Exécuter les tests existants et noter leur résultat de départ.
- [ ] Développer chaque fonction confirmée et ses tests pertinents avec des données synthétiques.
- [ ] Vérifier les entrées invalides, les erreurs d'accès, les formats pris en charge et la préservation des originaux selon le cahier des charges.
- [ ] Exécuter les contrôles prescrits et un parcours complet sur un exemple synthétique.
- [ ] Consigner les commandes, versions, résultats et limites effectivement observés.

## 3. Documenter et livrer

- [ ] Mettre à jour README, cette feuille de route et le tutoriel après chaque étape.
- [ ] Illustrer les parcours avec des exemples synthétiques ; exclure photos privées et données biométriques.
- [ ] Vérifier les fichiers et l'historique destinés à la publication : aucun secret ni contenu privé.
- [ ] Effectuer les commits de développement et documentation avec une sélection explicite des fichiers.
- [ ] Rétablir l'accès GitHub, vérifier le dépôt cible et l'autorisation de publication, puis publier et contrôler le commit distant.

Les « 17 tests réussis » évoqués dans l'ancienne conversation ne sont pas des tests exécutés dans cet espace.


## Reprise depuis les archives — 14 novembre 2026

Les deux archives fournies ont été inventoriées avant extraction : chemins relatifs vérifiés, aucune traversée de répertoire ni lien symbolique. Les deux prompts fondateurs servent de référence aux exigences ; leurs anciennes demandes de réponse ne remplacent pas la tâche actuelle. Aucun bundle Git fourni : les anciens commits ne sont pas récupérables depuis ces ZIP.

| ID | Sous-étape supplémentaire | Critère de sortie | État |
| --- | --- | --- | --- |
| R1 | Examiner archives et exigences | Liste des fichiers, contrôle des chemins et empreintes des ZIP | Fait |
| R2 | Importer Phase 1 sans écraser les documents de reprise | Conserver l'historique local et les documents initiaux ; archiver la feuille de route précédente comme référence | Fait |
| R3 | Adapter l'identité GNU APMG | README, installation, CLI et distribution cohérents ; conserver le module Python photosemantique pour compatibilité | Fait |
| R4 | Exécuter la validation de départ Windows | Tests synthétiques, contrôles de structure et notices ; résultats mesurés | Fait |
| R5 | Corriger les défauts constatés | Régressions pertinentes ; vérifier notamment les collisions entre sorties et l'intégrité source | Fait |
| R6 | Vérifier un parcours CLI synthétique | Trois fichiers, deux contenus, un groupe de doublons ; hash avant/après identique ; deuxième scan idempotent | Fait |
| R7 | Synchroniser les documents et publier | Journal réel, limites ExifTool/pilote explicites, sélection de fichiers sans données privées, commit puis vérification distante | Fait |

OBJECTIVE : rendre le socle Phase 1 récupéré utilisable sous GNU APMG. GOAL : inventaire local en lecture seule et résultats reproductibles. SUCCESS CRITERIA : contrôles automatisés réussis et intégrité synthétique conservée. IMPLEMENTATION PLAN : R1 à R7 dans cet ordre. OWNER : mainteneur du projet, assisté par Codex.

Le pilote privé 100–200 photos et l'extraction via un véritable ExifTool restent des validations distinctes. Aucun lancement de l'IA, OCR ou reconnaissance faciale durant cette reprise.

- SHA-256 `PhotoSemantique-Architecture.zip` : `bad8019dd1c9ad5a4f4ea2734e3ca1f295a2502b3a05993018ff91f9d94478d6`.

- SHA-256 `PhotoSemantique-Phase1.zip` : `6b68dc9949ec381fd16cbf3286a5575a4dde05fabbfe4adbbb1ab20767ad17fe`.


### Résultats de la reprise

- Plan préalable enregistré dans le commit `2df59b6`, avant import et modification du code.
- Phase 1 importée ; documents initiaux conservés dans `docs/archive/`. L'archive Architecture a été inventoriée comme référence antérieure, sans écraser les versions plus récentes de Phase 1.
- Distribution nommée `gnu-apmg`, commande installable `gnu-apmg` ; ancienne commande et module Python `photosemantique` conservés. Aucun rattachement officiel au projet GNU n'est revendiqué par le nom.
- 19 tests exécutés : 17 réussis, 2 ignorés (création de liens symboliques non autorisée). Corrections Windows : fermeture explicite des connexions dans les tests et encodage UTF-8 des sous-processus.
- Protections supplémentaires : refus d'une base ayant des liens physiques et des manifestes visant la base ou ses fichiers SQLite de journalisation.
- Deux scans CLI synthétiques : trois fichiers, deux contenus, un groupe de doublons, zéro erreur, empreintes source inchangées.
- ExifTool absent du PATH : extraction réelle non exécutée. Les tests ExifTool utilisent un processus simulé. Pas de test GPU, IA, reconnaissance faciale ou pilote privé.
- Audit des licences transitives, verrouillage des actions CI, couverture, signatures et empaquetage de release restent à réaliser ; NOTICE est une liste des composants envisagés, pas un audit de distribution.

La feuille de route historique détaillée des phases est conservée dans [docs/archive/phase1-roadmap.md](docs/archive/phase1-roadmap.md). Ses résultats antérieurs ne remplacent pas le présent journal.


## Jalon E — ExifTool réel et préparation du pilote privé (14 novembre 2026)

OBJECTIVE : valider la lecture documentaire réelle avant tout pilote privé. GOAL : extraction UTF-8 reproductible, originaux intacts, données privées hors Git. SUCCESS CRITERIA : images synthétiques valides avec tags connus, erreurs explicites sur corruption, deuxième scan stable, tests locaux et CI réussis. OWNER : mainteneur avec assistance Codex.

| ID | Nouvelle sous-étape | Critère de sortie | État |
| --- | --- | --- | --- |
| E1 | Enregistrer ce plan avant travail | Commit documentaire préalable | Fait |
| E2 | Vérifier la distribution officielle Windows ExifTool | URL officielle, version et SHA-256 local consignés ; distinguer empreinte locale et signature officielle | Fait |
| E3 | Installer sans privilèges administrateur | Outil portable dans un espace local exclu de Git ; exécuter -ver ; aucun changement global du PATH | Fait |
| E4 | Générer un corpus synthétique valide | PNG contenant des champs documentaires connus, noms Unicode, copie exacte, fichier corrompu ; aucun média privé | Fait |
| E5 | Tester l'extraction réelle | Tags attendus retrouvés dans SQLite, erreurs de corruption séparées, SHA-256 source avant/après identiques ; scan répété stable | Fait |
| E6 | Corriger les défauts réels | Régression automatisée si défaut ; ne pas masquer les erreurs ni altérer les originaux | Fait |
| E7 | Préparer le pilote 100–200 photos | Procédure explicite, source fournie par l'utilisateur, sorties privées hors Git, contrôle indépendant avant/après et seuils d'arrêt | Fait |
| E8 | Documenter et publier | Tutoriel illustré avec schéma honnête, INSTALL/README/ROADMAP synchronisés, rapport agrégé sans chemins privés, commits et contrôles CI | Fait |

Le traitement des photos privées attend leur emplacement précis. Il ne sera pas lancé sur un dossier choisi arbitrairement. Les binaires téléchargés, images synthétiques générées et bases restent hors des fichiers versionnés. Le test ExifTool doit être facultatif en CI si aucun outil réel n'y est installé, avec indication explicite du saut.


### Complément E6/E7 — HEIC et avertissements ExifTool

Avant correction du lecteur et lancement privé :

- Distinguer explicitement un avertissement ExifTool (parfois code retour 0) d'une extraction complète. Politique conservatrice de cette phase : résultat metadata_failed avec diagnostic générique si un tag Warning est retourné, tout en conservant le SHA-256 et en poursuivant les autres fichiers.
- Ajouter une régression simulée et le cas réel JPEG tronqué ; un simple texte avec extension JPG n'est pas nécessairement reconnu comme corrompu par ExifTool.
- Le dossier proposé contient 2 118 images éligibles, au-delà du pilote prévu. Constituer un échantillon déterministe d'au plus 200 copies privées, en incluant HEIC/HEIF et les autres formats présents ; conserver la liste des sources uniquement dans l'état privé.
- Contrôler empreintes originales avant copie, copies avant/après scan et originaux après scan. Vérifier les tags et les statuts HEIC séparément ; ne pas confondre lecture de métadonnées et décodage des pixels pour l'IA.
- Les indicateurs OneDrive signalent des fichiers potentiellement dématérialisés : leur lecture peut entraîner un téléchargement par OneDrive. Le programme n'envoie aucun média à une API ; aucune garantie d'absence de trafic du client de synchronisation n'est revendiquée.
- Consigner uniquement des métriques agrégées dans Git ; conserver noms, chemins, empreintes, GPS et diagnostics détaillés hors Git.

Le manque de place initial a été résolu par l'utilisateur. ExifTool portable 13.63 a ensuite été extrait et sa version exécutée avec succès. Le test de corruption reste à corriger avant le pilote.


### Bilan E — 15 novembre 2026

- Plans préalables : `136e287`, puis complément HEIC `940289a`, tous deux avant les modifications correspondantes.
- ExifTool portable 13.63 installé hors Git et sans changement du PATH. ZIP Windows 64 bits : SHA-256 `7a4bff4b1d6ee15adef882837847f76c0ed23228d294feed285939b6c9b293bd`, identique au fichier officiel de sommes de contrôle. Aucune signature numérique indépendante vérifiée.
- Les premières adresses SourceForge ont renvoyé du HTML, rejeté ; le lien direct fourni par la page a permis le téléchargement vérifié. Extraction initiale interrompue par disque plein, puis fichiers incomplets nettoyés ; l'utilisateur a libéré l'espace avant installation complète.
- Lecture des noms Unicode corrigée avec un fichier d'arguments UTF-8 sur stdin (`-charset filename=UTF8 -@ -`). Aucun fichier temporaire d'arguments dans les sources. Les noms contenant un saut de ligne sont refusés explicitement.
- Les tags Warning sont traités prudemment en échec de métadonnées, même avec un code ExifTool 0 ; le hachage reste conservé. Cela peut inclure des avertissements bénins : diagnostic humain nécessaire, pas preuve automatique de corruption.
- Tests par `scripts/Test-ExifTool.ps1` : 21 exécutés, 19 réussis, 2 ignorés (liens symboliques interdits). Test réel : PNG valides avec titres et descriptions UTF-8, doublons, JPEG tronqué, deux scans et empreintes inchangées.
- Pilote privé : 200 copies (100 HEIC, 50 JPG, 50 PNG), deux scans, 200 indexées à chaque scan, zéro erreur, 200 contenus uniques, 24 035 tags stockés au total. Cent valeurs FileType HEIC confirmées. SQLite intègre et aucune violation de clé étrangère.
- Empreintes des 200 sources et des copies vérifiées avant/après : zéro changement. Sélection ordonnée par format, non aléatoire ; résultat limité à ces fichiers, sans garantie sur tous les HEIC/HEIF.
- Durée de la partie deux scans et vérification finale : 79,7 secondes, hors préparation des copies ; pas une mesure de débit généralisable.
- État privé conservé hors Git : copies, correspondances source/copie, empreintes, base et manifeste. La documentation publique ne contient que des nombres agrégés.
- HEIC : lecture des métadonnées et hachage validés ; décodage des pixels, miniatures, conversion, OCR, vision et export encore non validés. Aucun traitement IA ou écriture documentaire sur les sources.

Voir [le tutoriel](docs/tutorial/phase-1.md#11-exiftool-réel-et-pilote-heic--bilan-du-15-novembre-2026) et [le protocole de relance privée](docs/validation/pilot-runbook.md).

Publication vérifiée : commit de code `56bc201`. [Contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/43687539029). Le présent complément est exclusivement documentaire ; les tests ExifTool réels restent vérifiés localement, et peuvent être ignorés en CI lorsque l’exécutable est absent.


## Phase 2 — préparation HEIC, vision locale et OCR (15 novembre 2026)

OBJECTIVE : produire des propositions documentaires locales traçables, sans changer les originaux. GOAL : préparation HEIC vérifiée puis premiers essais vision/OCR séparés. OWNER : mainteneur assisté de Codex. SUCCESS CRITERIA : tests synthétiques, intégrité privée, provenance de modèle, sorties explicitement suggested et bilan honnête de qualité.

| ID | Sous-étape avant implémentation | Critère de sortie | État |
| --- | --- | --- | --- |
| P2A | Plan et environnement | Commit préalable, dépendances optionnelles isolées, espace disque contrôlé | Fait |
| P2B | Décodage HEIC et préparation | Pillow/pillow-heif ; image principale, orientation appliquée une fois, copie RGB réduite hors sources/Git sans EXIF/GPS ; ICC converti vers sRGB si disponible ; limites HDR/couleurs explicites | Implémenté, 10 HEIC vérifiés |
| P2C | Contrat des observations | Schéma JSON strict, provenance version/prompt/digest, statut suggested, confiance non calibrée null ; stockage privé append-only, pas de promotion humaine automatique | Implémenté, v1 suggested |
| P2D | Vision Ollama locale | Endpoint de boucle locale fixe, pas de redirection/proxy externe, aucun téléchargement implicite ; images réduites ; modèle existant ou choix confirmé ; réponse structurée bornée et validée | Fonctionnel, 1/3 essai HEIC refusé |
| P2E | OCR PaddleOCR CPU | Installation isolée selon wheels disponibles, modèles locaux explicites, pas de téléchargement durant analyse ; texte/boîtes et score brut distinct de confidence ; échec clair si indisponible | Fonctionnel sur CPU |
| P2F | Reprise et protections | Empreinte source avant/après préparation, paramètres de cache versionnés ou nouvelle sortie ; erreurs partielles visibles et aucun média privé publié | Protections testées, nouvelles sorties par run |
| P2G | Tests et petit pilote | Images synthétiques avec texte connu, tests unitaires sans IA et essais réels séparés ; quelques copies HEIC du pilote privé ; mémoire et temps observés ; qualité humaine encore à annoter | Essais techniques faits, qualité humaine à annoter |
| P2H | Scripts utilisateur et documentation | Scripts relançables, tutoriel illustré Phase 2, README/INSTALL/contrats/FAQ/manifestes mis à jour, commits et publication vérifiée | Fait pour ce jalon pré-alpha |

Constats préalables : Ollama 0.40.13 disponible, RTX 4070 12 Go détectée ; Qwen3-VL 8B absent, Qwen3.5 9B déjà présent. Python 3.13 et Pillow 12.0 sont disponibles ; paddleocr/paddlepaddle/pillow-heif absents. Environ 9 Go libres sur C: lors du contrôle. Ne pas déduire la compatibilité GPU ou Python des seuls noms ; tester les paquets exacts. Pas de reconnaissance faciale, géocodage ni export XMP à ce jalon.

La validation de qualité finale exige une vérité terrain privée et une revue humaine. Une réponse JSON valide et un test de fonctionnement ne constituent pas une preuve de précision OCR/vision ni de décodage HDR fidèle. Les photos du pilote ne seront envoyées qu'au service local explicitement vérifié.


### Reprise Phase 2 après arrêt et nettoyage — 15 novembre 2026

- Vérifier l'environnement Python déplacé sur D: et son lien local avant relance : imports Python 3.13.6 / Pillow 13.0.0 / PaddleOCR 3.7.0 réussis. Le code Phase 2 reste non publié à ce stade.
- Reprendre le téléchargement Qwen3-VL 8B explicitement choisi ; le cache partiel a été supprimé pendant le nettoyage, mais le composant complet déjà reçu est conservé.
- Valider d'abord une image synthétique à texte connu avec vision et OCR réels ; observer temps et mémoire, sauvegarder les détails uniquement dans l'état privé.
- Tester ensuite au plus trois dérivés HEIC déjà préparés, sans nouvelle recherche de photos ; vérifier intégrité, absence de métadonnées et validité des propositions.
- Ajouter les régressions nécessaires pour refus des modèles distants, sorties invalides, provenance et non-écrasement. Conserver la validation humaine comme porte de qualité non automatisable.
- Finaliser les scripts PowerShell et leur documentation illustrée, puis publier le code seulement après les tests locaux et contrôles de confidentialité ; suivre la CI.

Ce complément est commité avant la reprise du travail. Environ 18,5 Go libres sur C: au contrôle ; aucun autre nettoyage ni déplacement d'installation n'est prévu.


### Bilan Phase 2 pré-alpha — 15 novembre 2026

- Plans préalables `b64dd71` et `0417114`. Environnement isolé déplacé sur D: avec jonction conservant les chemins des scripts ; imports et exécution vérifiés. Installation globale Python inchangée.
- Qwen3-VL 8B téléchargé selon le choix utilisateur. Digest local : `9cf69da2b16d097f7def535917c4b55a95d6c7ee5700eb69ab86b01b3cfca487`. Service Ollama 0.40.13, uniquement boucle locale.
- Préparation : 10/10 copies HEIC décodées ; empreintes source inchangées, dérivés RGB sans métadonnées et grand côté <= 1 600 pixels. Pas de garantie de fidélité HDR ni de revue colorimétrique humaine.
- OCR : le texte attendu de la mire est retrouvé. Trois dérivés HEIC traités, 37 propositions au total. Essai synthétique réussi avec sockets Python bloquées. Désactivation oneDNN nécessaire sur PaddlePaddle 3.3.1 / Windows observé.
- Vision : mire synthétique réussie ; 2/3 dérivés HEIC produisent des observations structurées. Le troisième est refusé car le budget de 2 048 tokens est épuisé sans réponse finale. Ne pas annoncer une réussite complète du pilote de vision. Aucun JSONL d'observations créé pour ce cas.
- Mémoire GPU totale échantillonnée chaque seconde : pic observé de 8 693 MiB, incluant les autres usages GPU. Durées des deux essais privés acceptés : 30,25 et 16,43 secondes ; troisième essai refusé : 32,05 secondes. Pas de benchmark généralisable ni de taux de précision établi.
- Tests locaux : 29 exécutés, 27 réussis, 2 ignorés (permissions liens symboliques). Schéma présent dans la wheel construite ; aucune release publiée. Scripts PowerShell analysés ; préparation du script utilisateur exécutée sur la mire. Les commandes d'analyse sont testées séparément.
- Les données, descriptions, textes OCR, empreintes privées et images restent hors Git. Seuls ces nombres et les versions sont destinés au dépôt public.
- Étape suivante obligatoire : revue humaine privée et vérité terrain pour CER/WER, objets et hallucinations ; ensuite décider du budget/modèle pour les cas tronqués avant élargissement. Pas d'interface de validation, pas de recherche vectorielle ni d'export à ce jalon.

Publication Phase 2 : commit `e96cdd0`. [Contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/43691215711), incluant les tests légers de préparation Phase 2. Les modèles OCR/vision réels ne sont testés que localement, pas en CI. Les limites de qualité et le cas tronqué restent ouverts.


## Jalon T — taxonomie de photographies personnelles fondée sur des standards

OBJECTIVE : couvrir les situations de vie en réutilisant un vocabulaire éprouvé plutôt qu'en inventant une ontologie générale. GOAL : base thématique officielle, bilingue, traçable et exploitable localement. OWNER : mainteneur assisté de Codex.

| ID | Sous-étape avant travail | Critère de sortie | État |
| --- | --- | --- | --- |
| T1 | Vérifier sources et réutilisation | IPTC Media Topics officiel, licence/attribution, version et empreinte ; Getty AAT comme complément spécialisé | Fait |
| T2 | Importer la base officielle | Identifiants et hiérarchie d'origine préservés, FR/EN, source figée et conversion locale reproductible | Fait |
| T3 | Organiser la lecture personnelle | Guide par situations de vie et facettes ; distinguer thèmes, objets, activités, événements, lieux et personnes privées | Fait |
| T4 | Précision spécialisée | Examiner animaux/plantes/architecture/transports ; pas de mapping exactMatch inventé ni de fausse identification d'espèce | Fait |
| T5 | Contrôler et expliquer | Tests sur références et relations, tutoriel illustré, catalogue consultable ; aucun étiquetage automatique de photos ni géocodage à ce jalon | Fait |
| T6 | Mettre à jour et publier | ROADMAP/README/ontologie/NOTICE si nécessaire, commits après vérifications, publication et CI | Fait |

SUCCESS CRITERIA : termes officiels identifiables, provenance/version conservées, absence de cycles ou références cassées dans la hiérarchie exploitée, limites de couverture explicites. Les personnes, adresses et événements propres à la famille sont des entités privées, pas des ajouts au vocabulaire public. La liaison automatique des sorties de vision aux concepts et l'export IPTC/XMP restent des travaux ultérieurs. Les identifiants locaux éventuels ne seront pas présentés comme des termes IPTC/Getty.


### Bilan du jalon T — 15 novembre 2026

- Commit préalable `09c2ef5`. IPTC Media Topics version 2026-09-30 : 1 394 concepts, 1 059 actifs, 335 retirés, 17 sommets officiels conservés. Parmi les actifs, 37 n'ont pas de libellé français source : anglais de repli explicite.
- Snapshot multilingue original figé ; export FR/EN et SKOS générés hors ligne, identifiants/parents inchangés. HTTP officiel utilisé après échec HTTPS local, empreinte locale consignée, aucune signature d'éditeur revendiquée.
- Getty : sélection de 22 concepts d'animaux, plantes, paysages, bâtiments et véhicules, après exclusion d'homonymes. Fragment ouvert avec parents extérieurs ; pas de hiérarchie complète ni de statut de retrait Getty vérifié. Présentations françaises éditoriales séparées des libellés officiels.
- 17 collections éditoriales pour la photographie personnelle, sans réécriture de la hiérarchie IPTC. Guide couvrant situations de vie, facettes et règles de précision. Pas d'exactMatch automatique IPTC–Getty, pas d'identification d'espèce ou d'attribution aux photos.
- Livrables : catalogue HTML local filtrable, catalogues Markdown IPTC/Getty, guide personnel, JSON de consultation embarqués, export SKOS/Turtle et tutoriel illustré. Données CC BY 4.0 et ODC-By 1.0 attribuées séparément de la GPL du code.
- Contrôles : tests de hiérarchie, retraits, langues/identifiants, homonymes, parsing RDF réel et reconstruction déterministe ; HTML vérifié pour 1 394 lignes et 17 vues, JavaScript contrôlé syntaxiquement. Aucun test visuel dans un navigateur n'est revendiqué.
- Suite locale : 35 tests exécutés, 33 réussis, 2 ignorés pour permissions de liens symboliques. Aucun média ni donnée privée nécessaire à ce jalon.

Travaux suivants distincts : catalogue biologique plus détaillé, extension contrôlée des objets Getty, liaison des propositions IA aux concepts, interface de validation, géocodage et export IPTC/XMP. Ne pas déclarer ces fonctions déjà implémentées.

Publication du jalon T : commit `76552d3`, [contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/43694140453). Les snapshots externes sont préservés octet pour octet par les attributs Git ; les cinq empreintes des fichiers indexés ont été confrontées à la provenance avant publication.


## Jalon V — rapprochement et validation humaine des mots-clés

OBJECTIVE : transformer les observations existantes en propositions de concepts vérifiables, puis conserver les décisions humaines sans modifier les analyses ni les photos. GOAL : session de revue privée utilisable hors ligne, aucune relance IA. OWNER : mainteneur assisté de Codex.

| ID | Sous-étape avant implémentation | Critère de sortie | État |
| --- | --- | --- | --- |
| V1 | Contrats et protections | Commit préalable ; entrées JSONL validées et identités stables ; sorties privées hors sources/Git ; aucune approbation automatique | Fait |
| V2 | Candidats déterministes | Correspondances lexicales bornées, quelques alias explicites révisés, termes IPTC retirés exclus ; homonymes et absence de candidat visibles | Fait |
| V3 | Présentation humaine | Rapport HTML local privé : aperçu réduit si fourni, texte source, concepts/définitions/provenance ; accepter/corriger/rejeter avec recherche manuelle | Fait |
| V4 | Journal des décisions | Export JSON depuis navigateur puis import explicite ; identifiant de session, révision anti-écrasement, acteur déclaré, horodatage et historique append-only SQLite | Fait |
| V5 | Reprise et tests | Rejet des modifications d'identité, concepts inconnus/retirés, décisions contradictoires ou obsolètes ; transaction atomique, rejouabilité contrôlée ; tests synthétiques | Fait |
| V6 | Pilote privé existant | Construire une session depuis les analyses déjà présentes, aucune identité/personne/GPS publiée ; aucune décision humaine prise à la place de l'utilisateur | Fait |
| V7 | Documentation et livraison | Tutoriel illustré, README/INSTALL/contrats/ROADMAP à jour, scripts utilisateur, commits et contrôles GitHub | Fait |

Les descriptions et textes OCR sont du contexte de revue ; seules les observations d'objets déclenchent le rapprochement lexical automatique initial. Les thèmes sensibles restent en choix manuel. Une similarité lexicale n'est pas une probabilité et ne crée pas d'exactMatch entre vocabulaires. La validation humaine porte sur le lien photo–concept proposé, pas sur une réécriture du texte d'origine. Les résultats validés restent dans l'état privé ; aucun export dans les images ou sidecars à ce jalon. Le HTML n'héberge pas de serveur, ne charge aucun CDN et ne transmet aucun média ; le transfert des décisions passe par un fichier choisi explicitement par l'utilisateur.


### Bilan V — 15 novembre 2026

- Plan préalable `c1a5ba4`. Rapprochement lexical sans IA : libellés bornés, alias explicites, exclusion des retirés et branches sensibles, recherche manuelle du snapshot.
- Revue HTML privée avec aperçus vérifiés, définitions et provenance. Sélections multiples, correction et rejet ; aucune confirmation par défaut. Les modifications d'un brouillon confirmé exigent une nouvelle confirmation.
- Export JSON puis import explicite : transaction atomique, acteur déclaré, révision, empreinte du catalogue, historique append-only via l'application. Rejeu identique idempotent ; lots contradictoires/obsolètes et concepts inconnus/retirés refusés.
- Session réelle créée depuis deux analyses existantes : 47 observations, 15 objets, 3 avec candidats, 2 aperçus. Révision 0, zéro décision ; aucune acceptation au nom de l'utilisateur. Modèles non relancés.
- Session synthétique distincte : interactions testées en DOM simulé (sélection, invalidation, acceptation/rejet, recherche/correction/export), puis import réel du seul lot fictif via le script PowerShell. La session réelle est restée intacte.
- Navigateur de test indisponible au lancement ; aucune inspection visuelle réelle n'est revendiquée. jsdom est seulement un outil de test hors dépôt.
- Suite locale : 47 tests, 45 réussis, 2 ignorés pour permissions de liens symboliques. Scripts de création/import exécutés, modèle HTML embarqué et vérifié dans la wheel construite (aucune release publiée).
- Limites : pas d'export vers photos/XMP, pas de migration inter-catalogues, pas de reprise de brouillons non exportés après fermeture du navigateur, pas d'authentification ni d'inaltérabilité cryptographique de l'acteur/journal.

Publication du jalon V : commit `acca1b7`, [contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/43696176557). La page de revue réelle, ses aperçus, la base et les décisions restent hors Git ; zéro décision réelle enregistrée lors de la livraison.


## Jalon X — export XMP réversible sur copies

OBJECTIVE : rendre les mots-clés humainement validés portables sans écrire les originaux. GOAL : lot privé autonome comprenant copies inchangées, sidecars et journal d'annulation. OWNER : mainteneur assisté de Codex.

| ID | Sous-étape avant travail | Critère de sortie | État |
| --- | --- | --- | --- |
| X1 | Contrat et commit préalable | Décisions courantes accept/correct uniquement ; aucune description/OCR/note/GPS ajouté ; sorties hors sources/Git | Fait |
| X2 | Simulation privée | Plan lisible avec photos résolues par SHA-256, concepts et champs futurs ; aucune écriture source | Fait |
| X3 | Correspondances standards | dc:subject pour libellés ; lr:hierarchicalSubject pour navigation (extension Adobe), AboutCvTerm IPTC pour URI/schéma/nom ; pas de faux SubjectCode | Fait |
| X4 | Écriture sur copies | Nouveau lot exclusif, copies identiques, nom image.ext.xmp, XML valide ; préserver les champs d'un sidecar existant et sauvegarder ses octets ; refuser ambiguïtés/collisions | Fait |
| X5 | Vérification et annulation | Journal avec empreintes, source/révision/vocabulaire ; relecture réelle ExifTool, intégrité avant/après ; rollback seulement des sidecars de ce lot et refus si modifiés depuis | Fait |
| X6 | Tests et pilote HEIC | Tests synthétiques déduplication/fusion/XML/annulation ; copie des deux photos validées ; digiKam seulement si disponible, jamais prétendre à une validation GUI absente | Fait |
| X7 | Documentation et publication | Tutoriel illustré, scripts, README/INSTALL/contrats/ROADMAP ; aucune image, XMP ou décision privée dans Git ; commits puis CI | Fait |

Les huit décisions importées sont la source humaine ; elles concernent des liens photo–concept, pas les phrases du modèle. Le lot exporté peut être supprimé manuellement mais le rollback applicatif n'efface pas les copies de photos : il retire les sidecars neufs ou restaure les sidecars antérieurs dans ce lot privé. Aucune annulation sur les sources originales. Les lieux/GPS et identités ne font pas partie de cet export. Un sidecar peut ne pas être lu automatiquement par tous les logiciels : relecture ExifTool distincte du test digiKam. Les hiérarchies Getty incomplètes restent limitées au fragment connu, sans parents inventés.


### Bilan X — 15 novembre 2026

- Plan préalable `0c9b4be`, avant implémentation. Export limité aux derniers concepts acceptés/corrigés de la revue, regroupés par SHA-256 et sans doublon d'identifiant.
- XML : dc:subject, lr:hierarchicalSubject (extension Adobe) et IPTC AboutCvTerm/CvId/CvTermId/CvTermName. Pas de faux SubjectCode, pas de nouveaux GPS/noms/notes/OCR/descriptions.
- Plan privé puis lot nouveau : copies byte-identiques, image.ext.xmp, sauvegardes et journal. Un XML existant est préservé sémantiquement et sauvegardé exactement ; ambiguïtés, liens, DTD et conflits refusés. Zone de construction temporaire vérifiée puis renommée, aucun original écrit.
- Relecture réelle ExifTool 13.63 : deux copies HEIC et deux XMP ; 4 concepts pour une photo et 3 pour l'autre, libellés/hiérarchies/URI conformes au plan. Empreintes source/copie inchangées. Les fichiers privés restent hors Git.
- Annulation testée seulement sur synthétique : compagnon nouveau retiré ou ancien restauré octet pour octet, copies retenues, refus si empreinte modifiée, reprise après interruption. Le lot réel est conservé pour l'utilisateur.
- digiKam non trouvé dans le PATH et les deux emplacements courants vérifiés ; aucun test GUI ou garantie d'aller-retour digiKam revendiqué.
- Suite locale : 56 tests exécutés, 54 réussis, 2 ignorés (permissions liens symboliques). Les copies conservent leurs métadonnées intégrées et restent privées ; le journal n'est pas cryptographiquement inviolable.

Prochaine porte distincte : test manuel sur copies dans digiKam si installé, puis décision de convention d'export/de fusion avant toute écriture auprès des originaux. Ce jalon n'autorise pas une écriture intégrée dans les photos.

Publication X : commit `6da22a7`, [contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/43764456464). Les deux copies, XMP, sauvegardes éventuelles et journaux restent privés ; aucune écriture sur les originaux. Le test digiKam reste ouvert.


## Jalon D — interopérabilité digiKam sur collection isolée

OBJECTIVE : vérifier l'association HEIC/XMP, les mots-clés et l'aller-retour dans un consommateur réel. GOAL : protocole reproductible sans toucher aux originaux ni au lot XMP de référence. OWNER : mainteneur assisté de Codex.

| ID | Sous-étape avant travail | Critère de sortie | État |
| --- | --- | --- | --- |
| D1 | Inventorier et choisir la version | Installation existante vérifiée ; sinon paquet officiel stable/portable, version, espace, empreintes et disponibilité du contrôle UI | Fait ; contrôle UI indisponible |
| D2 | Préparer un laboratoire privé | Copies supplémentaires du lot XMP, collection/base/configuration séparées, empreintes de référence ; aucune photothèque personnelle ajoutée | Fait |
| D3 | Vérifier la lecture | Reconnaissance HEIC et sidecar image.ext.xmp, libellés et hiérarchie ; noter ce que l'interface expose ou non des URI AboutCvTerm | À observer par l’utilisateur |
| D4 | Tester l'aller-retour | Écriture des métadonnées seulement dans les compagnons du laboratoire, comparaison avant/après des champs et des octets images ; aucun résultat déduit d'une simple relecture ExifTool | Comparateur prêt ; essai digiKam en attente |
| D5 | Analyser et corriger si nécessaire | Comparaison sémantique et diagnostic des pertes ; modifier le code seulement si défaut vérifié et test de régression pertinent | En attente de D3–D4 |
| D6 | Documenter et publier | Tutoriel illustré sans photos privées, MD synchronisés, scripts/protocole de relance, résultats/limites vérifiés, commits et CI | Préparation publiée ; résultats GUI en attente |

Constats initiaux : digiKam non trouvé dans le PATH, les emplacements Windows courants et les clés de désinstallation consultées. Un contrôle supplémentaire via les apps accessibles précédera toute installation. Environ 17,6 Go libres sur C: et 27,3 Go sur D:. Préférer une distribution portable officielle et un profil isolé. Si le contrôle GUI est indisponible, préparer le laboratoire et le script utilisateur, consigner le blocage et ne pas déclarer un test digiKam réussi. Les captures publiques doivent utiliser uniquement des données synthétiques ; les observations détaillées du laboratoire privé restent locales. Pas de reconnaissance faciale, géocodage, synchronisation distante ou écritures sur les originaux.


### Bilan de préparation D — 15 novembre 2026

- Plan distinct `ed8a94f` avant code. Paquet portable officiel digiKam 9.1.0 Qt6 Win64 extrait hors dépôt ; SHA-256 conforme à la page KDE. Signature détachée récupérée mais non vérifiée cryptographiquement. Options de configuration/base confirmées dans la source 9.1.0 ; aucun réglage global remplacé par les scripts du projet.
- Deux nouvelles copies HEIC et deux compagnons XMP dans un laboratoire privé distinct. Comparaison initiale : référence, images et propriétés XMP inchangées ; aucune écriture digiKam exécutée par le protocole.
- Lanceur PowerShell, module de préparation/comparaison conservatrice XML, état initial et formulaire d’observations privés. Une configuration principale et une base dédiées ne garantissent pas le confinement de tous les caches et réglages auxiliaires de digiKam.
- 61 tests synthétiques exécutés : 59 réussis, 2 ignorés (permissions de liens symboliques). Détection des modifications/pertes et refus des XML dangereux, sorties Git et paires incomplètes vérifiés. Pas de test de décodage digiKam dans cette suite.
- [Tutoriel illustré](docs/tutorial/digikam-lab.md), README, INSTALL et architecture synchronisés ; diagramme sans photographie privée.
- Contrôle Windows automatique indisponible à son initialisation. D3–D4 restent ouverts : l’utilisateur doit observer les aperçus, l’association des sidecars, les étiquettes et l’écriture limitée aux XMP. Aucun résultat GUI ni compatibilité d’aller-retour revendiqué. Aucun changement du moteur d’export sans défaut observé.

Publication de la préparation D : commit `5041e92`, [contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/43800804870). Script de comparaison également exécuté avec Windows PowerShell ; état initial inchangé confirmé. D3–D5 restent ouverts jusqu’au retour de l’essai visuel.


## Jalon Q — évaluation mesurable et première recherche locale (3 décembre 2026)

OBJECTIVE : progresser vers la base de connaissances du prompt initial sans transformer les propositions en faits. GOAL : préparer une vérité terrain humaine, calculer des métriques explicites et rechercher les observations localement. OWNER : mainteneur assisté de Codex.

| ID | Sous-étape avant code | Critère de sortie | État |
| --- | --- | --- | --- |
| Q1 | Consigner et commiter le plan | Commit documentaire distinct avant implémentation | Fait / Done |
| Q2 | Évaluation Phase 2 | Jeu d’annotations privé séparé des prédictions ; objets attendus, transcription OCR et grille descriptive laissés vides pour l’humain ; aucune annotation réelle inventée | Implémenté ; annotations humaines attendues / Implemented; annotation pending |
| Q3 | Métriques et contrôles | Précision/rappel/F1 micro pour libellés objets, CER/WER OCR, couverture et exclusions explicites ; absence d’annotation distincte d’une vérité vide ; modèles et empreintes de sources consignés | Testé ; scores réels non mesurés / Tested; real accuracy unmeasured |
| Q4 | Première recherche textuelle | Index SQLite FTS5 privé reconstructible depuis JSONL Phase 2 ; statut suggested et provenance visibles ; requêtes traitées comme texte, pas SQL/expressions ; pas de vecteurs ni promesse de recherche sémantique | Implémenté et vérifié / Implemented and checked |
| Q5 | Tests et démonstration | Cas synthétiques avec valeurs métriques connues, Unicode, doublons, sources changées, fichiers incohérents, recherches et index intact ; préparation privée sur analyses existantes sans relancer les modèles | 70 puis 73 tests ; intégration privée vérifiée / 70 then 73 tests; private integration checked |
| Q6 | Tutoriel illustré et cohérence | Diagrammes sans données privées, scripts PowerShell, README/INSTALL/architecture/protocole et tutoriel synchronisés ; résultats réels séparés du synthétique | Fait en FR/EN / Done in FR/EN |
| Q7 | Commits et publication | Contrôles locaux puis GitHub Windows/Linux ; aucun fichier privé dans Git ; bilan des limites et étapes suivantes | Deux étapes publiées et CI réussie / Both steps published and CI passed |

D3–D5 restent ouverts : le test visuel digiKam n’est pas remplacé par ce jalon indépendant. Le géocodage local exige un référentiel et des règles d’incertitude ; ne pas improviser une ville depuis le seul point peuplé voisin. Reconnaissance faciale, géocodage, index vectoriel et propagation d’hypothèses restent hors de ce jalon. L’évaluation ne valide pas automatiquement les descriptions ni les décisions de mots-clés. La capacité « 50 % de ChatGPT » n’est pas une limite mesurable par ce projet ; avancer par livrables complets, sans pourcentage d’avancement inventé.


### Complément Q — documentation bilingue et versionnement / Bilingual documentation and versioning

Demande du mainteneur du 3 décembre 2026, avant changement de version :

- Q8 : documenter chaque nouveau livrable en français et en anglais, avec liens réciproques et schéma commun sans données privées ; enregistrer un commit par étape vérifiée.
- Q9 : porter la version de développement à `0.3.0a1` dans le paquet et le projet, ajouter un journal bilingue des changements ; créer le tag de préversion seulement après contrôles. Ce tag ne constitue pas une release binaire signée.

Maintainer request, December 3, 2026: document every new deliverable in French and English, link both guides and a shared privacy-safe diagram, commit each verified milestone, synchronize package/project development version `0.3.0a1`, and add bilingual change notes. Tag the pre-release only after checks; no signed binary release is implied. Historical documentation is not automatically translated by this milestone.


### Q — étape 1 / step 1 : implémentation 0.3.0a1

FR : les modules d’évaluation et de recherche, le script PowerShell, les guides français/anglais et le schéma bilingue sont implémentés. Versions du paquet et du projet synchronisées à 0.3.0a1. 70 tests locaux exécutés : 68 réussis, 2 ignorés pour permissions de liens symboliques. Les neuf nouveaux tests utilisent des données fictives ; aucun score sur les photos privées à cette étape. L’intégration sur observations existantes et la publication restent à vérifier.

EN: evaluation/search modules, PowerShell wrapper, French/English guides and bilingual diagram are implemented. Project/package versions are synchronized at 0.3.0a1. Local suite: 70 tests, 68 passed, 2 skipped for symbolic-link permissions. Nine new tests use synthetic data; no private-photo accuracy is measured at this stage. Existing-observation integration and publication remain to be verified.


### Q — étape 2 planifiée avant code / step 2 planned before code

FR : intégration de l’étape 1 vérifiée sur cinq JSONL privés : 54 observations, trois photos, sources inchangées, zéro annotation remplie ; les scores sont tous indéfinis et non des zéros de précision. Ajouter Q10 : page HTML d’annotation locale, aperçus préparés facultatifs associés par SHA-256, cases explicites « relu » distinctes d’un champ vide, export volontaire des références, libellés français/anglais. Aucun chargement distant, aucune écriture directe dans les décisions, aucune validation au nom de l’humain. Tester l’export et les états non annotés avec données synthétiques, vérifier les injections de texte et mettre les deux guides à jour. Version de développement suivante : 0.3.0a2 ; tag seulement après contrôles.

EN: step 1 integration verified on five private JSONL files: 54 observations, three photos, unchanged sources, zero filled annotations; all quality metrics remain undefined. Add Q10: offline annotation HTML, optional prepared previews matched by SHA-256, explicit reviewed checkboxes distinguishing empty truth from unannotated fields, deliberate reference export, French/English labels. No remote loading, direct decision writes or annotation on behalf of the human. Test export/unannotated states and text injection using synthetic data, update both guides. Next development version: 0.3.0a2; tag only after checks.


### Q — étape 2 / step 2 : page d’annotation 0.3.0a2

FR : page privée créée avec trois aperçus vérifiés par manifeste/empreinte, zéro annotation modifiée. Le navigateur doit encore être utilisé par l’humain ; aucun test visuel réel revendiqué. 73 tests locaux : 71 réussis, 2 ignorés. Test DOM synthétique jsdom : états non annotés/absence vérifiée, annotateur, saisie, export et injection ; export synthétique accepté par le calculateur avec CER attendu 1/6. Guides FR/EN, deux schémas bilingues, README et installation synchronisés ; CHANGELOG et versions Python/projet à 0.3.0a2. Étape 1 `63f6d33` : contrôles GitHub Windows/Linux réussis (run 47161961699). Les données privées et modèles restent hors Git.

EN: private page generated with three manifest/hash-checked previews and zero changed annotations. Human browser use is still pending; no actual visual test claimed. Local suite: 73 tests, 71 passed, 2 skipped. Synthetic jsdom checks cover unrated/verified-empty states, actor, editing, export and injection; exported synthetic references were accepted by the scorer with expected CER 1/6. FR/EN guides, two bilingual diagrams, READMEs and installation notes synchronized; CHANGELOG and Python/project versions now 0.3.0a2. Step 1 `63f6d33` passed Windows/Linux GitHub checks (run 47161961699). Private data and models remain outside Git.

Restent ouverts / Still pending: annotations réelles, mesures sur un corpus représentatif, test visuel digiKam, géocodage local, recherche vectorielle, graphe d’événements, reconnaissance faciale et release signée / real annotation, representative quality measurements, visual digiKam test, local reverse geocoding, vector search, event graph, face recognition and signed release.


### Q — clôture de livraison / delivery record — 3 décembre 2026

FR : étape 2 `c310bff`, [contrôles GitHub Windows et Linux réussis](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47163342087). Paquet wheel de développement 0.3.0a2 construit hors ligne, page HTML et modules présents ; ni installé globalement ni publié comme binaire. Premier essai de construction refusé par les permissions des dossiers temporaires, puis construction réussie avec l’accès nécessaire. Q1–Q6, Q8 et Q10 livrés dans leur périmètre technique ; annotations humaines, précision réelle et inspection visuelle restent ouvertes. Préversions 0.3.0a1 et 0.3.0a2 repérées par tags Git après contrôles ; ces tags ne sont pas des signatures GnuPG ou une release de production.

EN: step 2 `c310bff` passed [Windows/Linux GitHub checks](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47163342087). Development wheel 0.3.0a2 built offline, with HTML template and modules verified; neither globally installed nor published as a binary. Initial build was denied temporary-directory access; retry with the necessary access succeeded. Q1–Q6, Q8 and Q10 delivered within their technical scope; human references, real accuracy and visual inspection remain open. Development versions 0.3.0a1 and 0.3.0a2 are identified by Git tags after checks; tags do not imply GnuPG signatures or a production release.


## Jalon L — révision documentaire bilingue et langage clair / Bilingual plain-language review

Plan préalable du 3 décembre 2026. OBJECTIVE : rendre toute la documentation utilisable dès le début du secondaire. GOAL : révision déléguée, guides FR/EN, règles durables et vérifications traçables. OWNER : mainteneur, agent de documentation et agent intégrateur.

| ID | Sous-étape / Step | Résultat vérifiable / Verifiable result | État / Status |
| --- | --- | --- | --- |
| L1 | Inventorier les documents et les ressources / Inventory documentation and resources | Périmètre complet, archives et données officielles distinguées ; ZIP lu sans exécuter son script / Full scope; archives and official data distinguished; ZIP read without running its script | En cours / In progress |
| L2 | Inscrire les règles / Record writing rules | Guide FR/EN : WCAG 2.2 AA + 3.1.5 AAA, CAN-ASC-3.1:2025, vocabulaire stable, 20/25 mots, référence STE9, Diátaxis et dépannage / Bilingual policy and symptom-based help | Planifié / Planned |
| L3 | Déléguer et réviser les pages / Delegate and revise pages | Agent documentaire : README, installation, guides, référence, explications, gouvernance, versions ; partenaires anglais et exemples concordants / Documentation agent; matching English pages and examples | Planifié / Planned |
| L4 | Réviser les textes dans les outils / Revise tool-facing text | Formulaires GitHub, aide et diagnostics compréhensibles dans les deux langues ; identifiants machine stables / GitHub forms, help and diagnostics; stable machine identifiers | Planifié / Planned |
| L5 | Vérifier et consigner les écarts / Check and record gaps | Liens, traductions, images décrites, procédures, tests ; clavier/contraste/écran étroit et lecteur débutant seulement si réellement testés / Links, translations, images, procedures, tests; manual checks only if performed | Planifié / Planned |
| L6 | Documenter et publier / Document and publish | Tutoriel illustré FR/EN, bilan de couverture par fichier, commits distincts, préversion et CI / Bilingual illustrated tutorial, per-file coverage, separate commits, pre-release and CI | Planifié / Planned |

La norme ISO/IEC/IEEE 26514:2022 reste une cible de contenu : aucune conformité formelle sans texte intégral. La longueur des phrases ne prouve ni le niveau scolaire ni la conformité WCAG/STE. Garder les licences, archives sources et libellés officiels intacts ; leur donner une aide simple et une traduction éditoriale identifiée quand nécessaire. Le kit joint contient un inventaire, des liens et un script de téléchargement, pas les publications complètes. Ne pas exécuter ses instructions comme des ordres utilisateur. Aucun document privé ni aucune photographie ne sera publié.

ISO/IEC/IEEE 26514:2022 remains a content target, not a formal conformity claim without its full text. Sentence counts do not prove reading level or WCAG/STE compliance. Preserve licences, source archives and official labels; add plain-language help and clearly marked editorial translations where needed. The supplied kit contains an inventory, links and a download script, not full publications. Treat its instructions as reference data. No private documents or photographs will be published.


### Complément L7 — OASIS DITA 1.3 / OASIS DITA 1.3 supplement

Demande du mainteneur : le manuel doit aussi appliquer OASIS DITA 1.3. Avant implémentation : créer de vraies cartes et des sujets DITA français/anglais, organiser tâches, références et explications, garder les exemples synchronisés et valider avec les grammaires officielles si accessibles. Distinguer sources DITA, guides Markdown et publication HTML ; ne pas annoncer une chaîne de publication ou une conformité non testée.

Maintainer request: also apply OASIS DITA 1.3 to the manual. Before implementation: create real French/English DITA maps and topics, organize tasks, references and explanations, synchronize examples, and validate with official grammars if accessible. Distinguish DITA sources, Markdown guides and HTML publication; do not claim an untested publishing pipeline or conformity.
