# Géocodage local : conception future

[English](offline-geocoding.en.md)

Le géocodage transforme une position ou une adresse en information de lieu.
Ce module n’est pas implémenté dans GNU APMG 0.3.0a3.
Aucune commande de géocodage n’est disponible.

Le GPS d’une photo estime sa position de prise de vue. Il ne décrit pas forcément le lieu visible.
Un point habité proche ne prouve pas une adresse civile.
Une future proposition devra conserver méthode, précision, incertitude et date de la source.

La conception privilégie des données OpenStreetMap locales.
Un service Nominatim auto-hébergé reste une option à étudier, avec son coût de stockage et d’entretien.
Aucune coordonnée privée ne doit être envoyée au service public.
Les conditions d’un service devront être vérifiées au moment de son usage.

Consultez la [politique officielle Nominatim](https://operations.osmfoundation.org/policies/nominatim/), la [confidentialité](../../PRIVACY.md) et la [feuille de route](../../ROADMAP.md).
