# Spicetify Android · Lecture et paroles

**[Télécharger l’APK 1.5.4](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.4/Spotify-Spicetify-Adblockify-1.5.4.apk)** · [Nouveautés](https://github.com/nabox31/spicetify-android-perso/releases/tag/v1.5.4) · [Guide illustré](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.4/Guide-Lecture-1.5.4.html) · [Toutes les versions](https://github.com/nabox31/spicetify-android-perso/releases)

Édition personnelle pour Android ARM64, basée sur Spotify 9.2.4.2644 et le [portage communautaire Spicetify avec Adblockify 1.5.1](https://github.com/Seregaosm66pon/morphe-patches-adblockify/releases/tag/v1.5.1). Le numéro 1.5.4 désigne cette édition indépendante de Spotify et de Spicetify.

**Cette version n’active pas Spotify Premium.** Le masquage de l’onglet agit uniquement sur la navigation. L’accès aux fonctions du catalogue dépend de Spotify.

## Installer l’APK

1. Sur Android ARM64, télécharge [Spotify-Spicetify-Adblockify-1.5.4.apk](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.4/Spotify-Spicetify-Adblockify-1.5.4.apk) (162,1 Mo).
2. Ouvre l’APK et choisis **Mettre à jour** si une version de cette édition signée avec la même clé est déjà installée. Garde l’application installée pour conserver tes réglages.

L’application du Play Store utilise une autre signature. Une désinstallation efface les données locales et les téléchargements. Vérifie tes sauvegardes et tes accès avant toute modification.

## Nouveautés de la 1.5.4

- Position précise permet de sauter de 15 secondes ou de saisir les minutes et les secondes. Maintiens le bouton aléatoire du lecteur pour y accéder.
- Les paroles synchronisées suivent la lecture. Recherche facultative via LRCLIB et import de fichiers TTML ou LRC.
- Adblockify est actif par défaut, sauf choix antérieur. Le module rétablit le son après une déconnexion du lecteur pendant une annonce.

Chaque [publication](https://github.com/nabox31/spicetify-android-perso/releases) à partir de la 1.5.4 contient l’APK et ses nouveautés en français. Pour compiler toi-même, le [module MPP](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.4/Spicetify-Lecture-1.5.4.mpp) et les [instructions de compilation](COMPILATION.md) sont disponibles séparément.

## Paroles synchronisées

Ouvre **Spicetify → Paroles synchronisées**, ou maintiens le bouton aléatoire du lecteur puis choisis **Paroles synchronisées**. Le nouveau raccourci prend la place du bouton de paroles lorsque Spotify expose un bouton Android reconnu. L’écran reste accessible via Spicetify si la vue native n’est pas reconnue. Désactive **Remplacer le bouton Paroles** dans les options de l’extension pour garder le bouton d’origine.

- Au premier usage, touche **LRCLIB → Activer** si tu souhaites rechercher les paroles en ligne. Lorsque le panneau est ouvert, le titre, l’artiste, le nom de l’album et la durée sont envoyés à [LRCLIB](https://lrclib.net/docs). La recherche dépend de la disponibilité des textes dans ce catalogue. Un texte sans horodatage reste fixe.
- **Importer** associe un fichier synchronisé LRC ou TTML en UTF-8 au titre en cours sur cet appareil. La copie locale passe avant la recherche en ligne. Les fichiers TTML avec syllabes peuvent s’afficher mot par mot. Les chœurs, la romanisation et les traductions ne sont pas pris en charge.
- Touche une ligne pour accéder au passage si Spotify autorise le déplacement. Ajuste le décalage par titre avec les boutons de 0,25 seconde. Un appui long au centre remet le décalage à zéro.

Cette extension Android lit notamment les TTML utilisés par [Spicy Lyrics sur ordinateur](https://github.com/Spikerko/spicy-lyrics). Elle n’utilise pas le service privé du projet. Les [conditions de Spicy Lyrics](https://github.com/Spikerko/spicy-lyrics/blob/main/docs/terms.md) encadrent séparément l’accès à leur base.

## Contrôler la lecture

**Position précise** ajoute **Lire maintenant** au menu Spicetify d’un titre et un raccourci par appui long sur le bouton aléatoire. Le panneau propose des sauts de 15 secondes et une saisie des minutes et des secondes. Désactive **Accès rapide** dans les réglages de Position précise pour retrouver le geste Shuffle+.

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

Les thèmes, raccourcis et filtres visuels sont conservés. Les thèmes nécessitent Android 11 ou plus récent. Pour régler le [portage d’Adblockify de rxri](https://github.com/rxri/spicetify-extensions#adblockify), ouvre **Spicetify → Extensions → Spicetify Marketplace → Extensions**, puis recherche **adblockify**. Il est actif par défaut, sauf si un choix antérieur est enregistré. La tentative de saut est facultative. Le filtre expérimental **Spicetify → Ads → Block ad slot requests** peut être coupé si la lecture se comporte mal. [Guide d’activation](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.1/Guide-Adblockify.html)

Après activation, la mise en sourdine peut affecter le volume multimédia d’autres applications. Les annonces peuvent durer jusqu’au bout. Les deux filtres visuels de **Spicetify → Ads** restent actifs par défaut.

## Vérifications et sources

Sur émulateur Android 16 sans compte, la signature et l’installation par-dessus la version précédente ont été vérifiées. Les tests avec lecteur simulé couvrent la barre de position, les sauts, le refus de commande, l’import d’un TTML de démonstration, la synchronisation, le choix d’un résultat LRCLIB simulé et la remise du son après annonce ou déconnexion. Les services réels de lecture et les variantes du bouton natif sur un compte connecté restent à confirmer.

SHA-256 de l’APK  
`3d8c14175771e3c4f1f85aab2d74f9c39648515a22a1ed54ca01b50fe5a19031`

SHA-256 du module MPP  
`d67f779abe0510b07859f2836a5ff896e90d1ecd7ef538ca1f5612ba3967334f`

[Modifications et compilation](COMPILATION.md) · [Source de base](https://github.com/Seregaosm66pon/morphe-patches-adblockify/tree/f619446144146775001df8cb93b8572404dff3b1) · [Spicetify Android](https://github.com/spicetify/morphe-patches) · [Crédits](THIRD_PARTY_NOTICES.md)

Les modifications de l’extension sont sous [GPL v3](LICENSE) avec la [notice du projet d’origine](NOTICE). Spotify et les contenus du catalogue restent la propriété de leurs ayants droit.
