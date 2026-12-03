# Licences : sources et limites

[English](licenses.en.md)

Le [texte intégral GPL-3.0-only](../../COPYING) définit la licence du code original.
Cette page est un inventaire de travail, pas un avis juridique ni une licence de remplacement.
Les textes de licence et les notices des sources restent inchangés.

| Élément étudié | Licence indiquée par les sources du projet | Revue nécessaire avant redistribution |
| --- | --- | --- |
| Code GNU APMG | GPL-3.0-only | Auteurs et source correspondante |
| Python | PSF License v2 | Composants réellement inclus |
| Ollama | MIT pour le logiciel | Modèles et distribution séparément |
| Qwen3-VL-8B-Instruct officiel | Apache-2.0 | Révision et modèle quantifié exacts |
| PaddleOCR | Apache-2.0 | Poids, PaddlePaddle et dépendances |
| ExifTool | Conditions de Perl, Artistic ou GPL | Paquet exact si inclus |
| SQLite de base | Domaine public | Extensions éventuelles |
| Données IPTC | CC BY 4.0 | Attribution et transformations |
| Données Getty | ODC-By 1.0 | Attribution et sélection |
| Données OpenStreetMap, futures | ODbL 1.0 | Obligations des données, distinctes du code |
| Nominatim, futur | Licences variables selon composants | Version et fichiers exacts |

Ces indications ne valident pas un ensemble distribué.
Les binaires et modèles ne sont pas distribués ici ; les vocabulaires publics le sont.
Leurs [attributions et provenance](../../third_party/vocabularies/README.md) précisent les transformations.

## Avant une publication

Une nomenclature logicielle (SBOM) liste les composants réellement distribués.
Le manifeste actuel de conception ne remplace pas cette liste.
Une licence inconnue, une provenance absente ou une obligation non satisfaite bloque la publication jusqu’à revue.
Les outils automatiques aident l’inventaire ; ils ne prouvent pas seuls une compatibilité juridique complète.

Consultez la [génération de NOTICE](notice-generation.md), le [choix DCO](dco-vs-cla.md) et les [contrôles de publication](../release-checklist.md).
Sources officielles : [licence Python](https://docs.python.org/3/license.html), [licence PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR/blob/main/LICENSE), [modèle Qwen officiel](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct), [conditions SQLite](https://www.sqlite.org/copyright.html).


## Ressources du manuel HTML

Les styles HTML générés proviennent de DITA-OT 4.4.2, sous Apache-2.0.
Les [notices conservées](../../third_party/manual-publication/README.md) accompagnent chaque publication HTML.
Les générateurs restent installés séparément.
