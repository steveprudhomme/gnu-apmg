# Signaler une faille

[English](SECURITY.en.md)

Une faille est un défaut qui peut compromettre les données ou le fonctionnement du programme.
La version 0.3.0a3 est expérimentale ; aucune version de production signée n’est disponible.

## Choisir un canal

1. Vérifiez si le dépôt propose un canal privé de signalement de sécurité.

   Résultat attendu : un canal explicitement publié et vérifiable, avant tout envoi sensible.

2. Transmettez un exemple fictif par ce canal vérifié.

   Résultat attendu : le défaut peut être compris sans photo, identité, coordonnées ou secret réels.

Si aucun canal privé n’est disponible, suspendez l’envoi sensible.
Cette page ne confirme pas l’activation du signalement privé GitHub.
Les demandes publiques ne doivent contenir aucune donnée personnelle.

## Protections et limites

L’inventaire lit les originaux et écrit ses résultats hors des sources et de Git.
La vision utilise Ollama sur l’adresse locale `127.0.0.1:11434`.
L’OCR, la reconnaissance optique de caractères, utilise des modèles locaux explicitement indiqués.
Son blocage des connexions Python ne remplace pas un pare-feu du système.
L’installation peut télécharger des outils et modèles ; l’analyse ne télécharge pas automatiquement un modèle absent.

Les tests de chemins et de fichiers ne constituent pas un audit de sécurité complet.
Le chiffrement, les sauvegardes et les permissions du poste restent à gérer selon l’usage.
Les journaux privés ne sont pas des preuves cryptographiques inviolables.

## Si une donnée privée a été publiée

La suppression d’un fichier dans le dernier commit peut laisser des copies dans l’historique, les caches ou les copies du dépôt.
Prévenez le mainteneur par un canal privé vérifié, sans répéter la donnée exposée publiquement.
Consultez la [politique de confidentialité](PRIVACY.md) et les [conditions de publication](docs/release-checklist.md).
