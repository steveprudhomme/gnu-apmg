# Vérifier le fichier NOTICE

[English](notice-generation.en.md)

`NOTICE` réunit des attributions à partir du [manifeste de conception](../../third_party/manifest.json).
Il ne détecte pas automatiquement les dépendances installées.
Exécutez les commandes depuis la racine du projet.

1. Vérifiez le fichier existant sans le modifier.

   ```powershell
   python scripts/generate_notice.py --check
   ```

   Résultat attendu : le contrôle réussit si `NOTICE` correspond au manifeste.

2. Régénérez `NOTICE` seulement après une modification revue du manifeste.

   ```powershell
   python scripts/generate_notice.py
   ```

   Résultat attendu : les attributions reflètent ce manifeste.

Avant une distribution, une nomenclature logicielle (SBOM) doit décrire les paquets, modèles et binaires réellement inclus.
Le contrôle actuel ne remplace ni cette liste ni une revue des licences.
Consultez l’[inventaire des licences](licenses.md) et les [conditions de publication](../release-checklist.md).
