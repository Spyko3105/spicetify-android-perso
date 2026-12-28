# Spicetify Android · Lecture et file

**[Télécharger le module Spicetify 1.5.2](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.2/Spicetify-Lecture-1.5.2.mpp)** · [Guide illustré](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.2/Guide-Lecture-1.5.2.html) · [Toutes les versions](https://github.com/nabox31/spicetify-android-perso/releases)

Édition personnelle pour Android ARM64, basée sur Spotify 9.2.4.2644 et le [portage communautaire Spicetify avec Adblockify 1.5.1](https://github.com/Seregaosm66pon/morphe-patches-adblockify/releases/tag/v1.5.1). Le numéro 1.5.2 désigne cette édition indépendante de Spotify et de Spicetify.

**Ce module n’active pas Spotify Premium.** Le masquage de l’onglet agit uniquement sur la navigation. L’accès aux fonctions du catalogue dépend de Spotify.

## Installer le module

Le fichier MPP s’utilise avec un outil de patch compatible. Il ne s’installe pas comme un APK. [Voir les versions compatibles et les six options à sélectionner](COMPILATION.md). Cette publication contient le module libre et son guide. Elle ne contient pas l’application Spotify.

Une installation Android ne peut remplacer une application existante que si leurs signatures correspondent. Une désinstallation efface les données locales et les téléchargements. Vérifie tes sauvegardes et tes accès avant toute modification.

## Contrôler la lecture

Ouvre **Profil → Paramètres et confidentialité → Spicetify → Lecture et file**. Shuffle+ et Play Next sont actifs par défaut. Les choix déjà enregistrés sont conservés.

| Action | Utilisation |
| --- | --- |
| Changer l’ordre de lecture | Sur une playlist, ouvre **⋯ → Spicetify → Lire dans l’ordre** ou **Mélanger cette playlist**. Dans le panneau, **Dans l’ordre** et **Aléatoire** relancent la liste ou l’album en cours depuis le début. |
| Avancer ou reculer | Lance un titre, puis touche la barre de **Lecture et file** ou fais glisser son curseur. Elle reste grisée si la position ne peut pas être modifiée. |
| Préparer les prochains titres | Sur un titre, choisis **⋯ → Spicetify → Ajouter à ma file**. Utilise **↑**, **↓**, **Retirer** et **Mélanger la liste**. Pour un seul titre, **Écouter juste après** l’envoie directement. |
| Envoyer la sélection | **Écouter après le titre en cours** insère la sélection en tête de la file Spotify. **Copier la suite depuis Spotify** prépare une copie de 100 titres maximum. L’envoi conserve la file existante et peut créer des doublons. |
| Masquer Premium | **Spicetify → Home and navigation → Hide Premium tab** est coché par défaut. Pour réafficher l’onglet, décoche-le et relance l’application. |

Spotify peut refuser la recherche dans un morceau, la [lecture dans un ordre choisi](https://support.spotify.com/fr/article/shuffle-play/) ou la [modification de la file](https://support.spotify.com/fr/article/play-queue/) selon le compte et le contenu. Cette édition ne change pas l’abonnement ni la barre d’origine.

## Écouter hors connexion

**Catalogue Spotify.** Avec Premium, télécharge une playlist ou un album en appuyant sur **Télécharger** dans Spotify. Pour un titre seul, ajoute-le à une playlist. Sans abonnement, seuls les podcasts sont téléchargeables selon [l’aide Spotify](https://support.spotify.com/fr/article/listen-offline/).

**Fichiers personnels.** Dans **Lecture et file → Hors connexion**, touche **Importer des fichiers audio**. Le sélecteur Android permet de choisir des fichiers sur l’appareil ou dans un fournisseur cloud disponible. Les copies sont privées à l’application sur cet appareil. Les listes sont conservées sur l’appareil, sans séparation par compte Spotify. Jusqu’à 20 fichiers par import, 256 Mo par fichier et 100 éléments par liste. Fermer le panneau ou changer d’onglet arrête le lecteur local. **Retirer** efface uniquement la copie. Les originaux restent à leur emplacement.

## Adblockify et personnalisation

Les thèmes, raccourcis et filtres visuels sont conservés. Les thèmes nécessitent Android 11 ou plus récent. Pour activer le [portage d’Adblockify de rxri](https://github.com/rxri/spicetify-extensions#adblockify), ouvre **Spicetify → Extensions → Spicetify Marketplace → Extensions**, puis recherche **adblockify** et active-le. Le réglage est désactivé lors d’une première installation. [Guide d’activation](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.1/Guide-Adblockify.html)

Après activation, la mise en sourdine peut affecter le volume multimédia d’autres applications. Les annonces peuvent durer jusqu’au bout. Les deux filtres visuels de **Spicetify → Ads** restent actifs par défaut.

## Vérifications et sources

Testé sur émulateur Android 16 sans compte. L’installation par-dessus la 1.5.1, le masquage de l’onglet dans les réglages, l’import de deux fichiers silencieux, la lecture sans réseau, la barre locale, le passage au titre suivant et le réordonnancement ont été vérifiés. Les actions de file, les refus de commande et les annonces ont été testés sur des données simulées. La lecture en ligne et la navigation d’un compte connecté restent à confirmer.

SHA-256 du module MPP  
`cd4fab94ba8c6872b39bd6269f0c6b0f5c0af7dc277c5c6dc6c2a80ea6f7d43b`

[Modifications et compilation](COMPILATION.md) · [Source de base](https://github.com/Seregaosm66pon/morphe-patches-adblockify/tree/f619446144146775001df8cb93b8572404dff3b1) · [Spicetify Android](https://github.com/spicetify/morphe-patches) · [Crédits](THIRD_PARTY_NOTICES.md)

Les modifications de l’extension sont sous [GPL v3](LICENSE) avec la [notice du projet d’origine](NOTICE). Spotify et les contenus du catalogue restent la propriété de leurs ayants droit.
