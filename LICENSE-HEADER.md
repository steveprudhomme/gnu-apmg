# Préparer un en-tête de fichier

[English](LICENSE-HEADER.en.md)

Un en-tête identifie les auteurs et la licence d’un fichier.
SPDX est un format d’identifiants lisibles par les outils.
Le [texte intégral de la licence](COPYING) fait autorité.
Le modèle ci-dessous est conservé intégralement ; adaptez seulement les champs d’identité et de description.

```python
# <Description en une ligne du rôle de ce fichier>
# Copyright (C) 2026 <Nom de l'auteur> <<adresse-courriel-publique-consentie>>
# SPDX-FileCopyrightText: 2026 <Nom de l'auteur> <<adresse-courriel-publique-consentie>>
# SPDX-License-Identifier: GPL-3.0-only
#
# Ce programme est un logiciel libre : vous pouvez le redistribuer et/ou le modifier
# selon les termes de la GNU General Public License version 3 telle que publiée
# par la Free Software Foundation.
# Ce programme est distribué sans AUCUNE GARANTIE ; voir COPYING.
```

1. Remplacez la description par le rôle du fichier.

   Résultat attendu : une phrase décrit ce fichier.

2. Renseignez les titulaires réels et leurs coordonnées publiques autorisées.

   Résultat attendu : aucun nom ni courriel n’est inventé.

3. Conservez les notices existantes des autres auteurs et des tiers.

   Résultat attendu : leurs crédits et leurs licences restent présents.

Le modèle français reste inchangé dans la version anglaise pour préserver son texte de licence.
Consultez les [exceptions documentaires](docs/redaction/exceptions.md).
