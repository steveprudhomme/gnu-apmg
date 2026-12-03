# Comprendre les textes conservés

[Read preservation rules in English](exceptions.en.md) · [Ouvrir les règles de rédaction](README.md)

Les règles de langage clair couvrent toute la documentation du projet.
Certains textes doivent rester fidèles à leur source.
Leur conservation n'exempte pas le projet de les expliquer simplement.

| Texte | Traitement |
| --- | --- |
| `COPYING` | Texte officiel GPLv3 conservé. Les guides expliquent son rôle sans le remplacer. |
| Avis de droits et modèle de licence | Formulation juridique conservée. Une explication bilingue accompagne le modèle. |
| Archives dans `docs/archive/` | Texte historique conservé. Les avertissements et compagnons anglais expliquent son époque. |
| Ancienne feuille de route | Copie exacte du texte Git avant réorganisation. La feuille de route actuelle donne les prochaines tâches. |
| Catalogues IPTC et Getty générés | Libellés officiels et identifiants préservés. Une aide anglaise accompagne les listes. |
| Données de `third_party/vocabularies/` | Sources et licences tierces inchangées. Elles ne deviennent pas une traduction du projet. |
| Clés JSON, commandes et codes d'erreur | Identifiants conservés pour les logiciels. L'aide humaine explique leur sens dans les deux langues. |
| PDF, HTML5, man et Info générés | Régénérés depuis DITA. Les corrections éditoriales se font dans les sujets DITA. |

Les catalogues générés sont `IPTC-CATALOGUE.md` et `GETTY-SELECTION.md` dans `docs/ontology/`.
Leur régénération doit rester reproductible.
Une traduction éditoriale n'est jamais présentée comme un libellé officiel.

Le kit de ressources ne contient pas les normes complètes.
Ses liens sont conservés dans [l'inventaire des ressources](resources.json).
Le script fourni n'a pas été exécuté.
Les normes et grammaires téléchargées restent hors du dépôt.

Le [bilan de revue](audit.md) sépare contrôle automatique, révision éditoriale et essais non réalisés.
Une exception conserve une source ; elle n'annonce pas une conformité.

Les anciennes sources LaTeX ont été retirées après vérification du PDF produit avec FOP.
Les fichiers `.texi` sont générés ; seul GNU Texinfo produit les fichiers `.info`.
