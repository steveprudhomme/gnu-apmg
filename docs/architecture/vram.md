# Mémoire de la carte graphique

[English](vram.en.md)

La VRAM est la mémoire de la carte graphique. Le poste pilote dispose d’une NVIDIA RTX 4070 de 12 Go.
Windows, les autres applications et les calculs utilisent aussi cette mémoire.
La taille du fichier de modèle ne correspond pas à toute la mémoire nécessaire.

## Choix du pilote

La vision utilise Qwen3-VL 8B avec Ollama. L’OCR, la reconnaissance optique de caractères, utilise le processeur séparément.
Le pilote évite de lancer vision et OCR sur la carte graphique en même temps.
Une variante de modèle plus petite reste une piste à évaluer, sans remplacement silencieux du modèle choisi.

## Mesure enregistrée

Le pic total observé était de 8 693 MiB, avec un relevé chaque seconde.
Le contexte était de 4 096 et le budget de génération de 2 048 tokens, des unités de texte du modèle.
Deux essais privés acceptés ont duré 30,25 s et 16,43 s, chargement et déchargement inclus.
Un troisième essai a été refusé pour réponse incomplète.

Ces essais ne garantissent pas le fonctionnement de chaque image ou contexte sur 12 Go.
Ils ne permettent pas de percentile fiable. Les futurs bilans doivent distinguer mémoire, durée et échecs.
Consultez le [tutoriel Phase 2](../tutorial/phase-2.md).
