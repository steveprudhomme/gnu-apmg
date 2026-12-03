# Prepare a file header

[Français](LICENSE-HEADER.md)

A header identifies a file's authors and licence.
SPDX is an identifier format that tools can read.
The [full licence text](COPYING) is authoritative.
The template below is preserved in full; adapt only identity and description fields.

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

1. Replace the description with the file's purpose.

   Expected result: one sentence describes the file.

2. Enter the actual rightsholders and their authorized public contact details.

   Expected result: no name or email address is invented.

3. Preserve existing notices for other authors and third parties.

   Expected result: their credits and licences remain present.

The French template remains unchanged in this English page to preserve its licence wording.
Read the [documentation exceptions](docs/redaction/exceptions.en.md).
