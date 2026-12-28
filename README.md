# Spicetify Android avec Adblockify

**[Télécharger l’APK 1.5.1](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.1/Spotify-Spicetify-Adblockify-1.5.1.apk)** · [Guide illustré](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.1/Guide-Adblockify.html) · [Toutes les versions](https://github.com/nabox31/spicetify-android-perso/releases)

Spotify 9.2.4.2644 pour Android ARM64, avec les thèmes, les raccourcis et les extensions de Spicetify Android. Cette édition utilise le [portage communautaire 1.5.1](https://github.com/Seregaosm66pon/morphe-patches-adblockify/releases/tag/v1.5.1) d’[Adblockify de rxri](https://github.com/rxri/spicetify-extensions#adblockify). Elle est indépendante de Spotify. Les thèmes nécessitent Android 11 ou plus récent.

## Installer

- **Depuis la version 1.4.0 de ce dépôt**, ouvre le nouvel APK et choisis **Mettre à jour** sans désinstaller. Les deux APK ont la même signature.
- **Depuis Spotify du Play Store**, vérifie tes accès et la synchronisation de tes playlists avant de retirer l’application officielle. Les signatures sont différentes. La désinstallation supprime les données locales et les titres téléchargés hors ligne.

## Activer Adblockify

1. Dans Spotify, ouvre **Profil → Paramètres et confidentialité → Spicetify**.
2. Choisis **Extensions → Spicetify Marketplace → Extensions**.
3. Recherche **adblockify** et active l’interrupteur. Il est désactivé au départ.
4. Retourne dans **Spicetify → Extensions → adblockify** pour régler les options.

| Réglage | État initial | Effet attendu |
| --- | --- | --- |
| Mute audio ads | Actif une fois l’extension activée | Coupe le volume multimédia du téléphone pendant les annonces détectées. Cela peut affecter d’autres applications. |
| Try skipping ads | Désactivé | Tente de passer une annonce. Spotify peut refuser. |
| Spicetify → Ads | Deux filtres actifs | Masque certaines publicités visuelles de l’accueil, de la navigation et du lecteur. |

Les annonces peuvent durer jusqu’au bout, même en sourdine. Les extensions marquées **Desktop only** restent réservées au client pour ordinateur.

## Vérifications

Sur émulateur Android 16, la mise à jour par-dessus la 1.4.0 a réussi. Le réglage du Marketplace a persisté après relance. Avec une annonce simulée et un contrôleur de volume de test, la mise en sourdine, le rétablissement du son et le respect d’un volume déjà coupé ont été vérifiés. Sans compte connecté, le lecteur et Cosmos renvoyaient une erreur 404. La lecture et les annonces réelles restent à tester.

| Élément | SHA-256 |
| --- | --- |
| APK 1.5.1 | `de41b321ec6eb97b6b10e74ad049ff9435784677ad97ace532156246e953ddfe` |
| Certificat de signature | `654a20669abfa52c9662d96a0946545a9c36f651bdfd2d38409f547b9b3e25cc` |

[Spicetify Android](https://github.com/spicetify/morphe-patches) · [Source du portage](https://github.com/Seregaosm66pon/morphe-patches-adblockify/tree/v1.5.1) · [Morphe Desktop](https://github.com/MorpheApp/morphe-desktop/releases/tag/v2.9.0)
