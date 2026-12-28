# Spicetify Android · Lecture et paroles

**[Télécharger l’APK 1.5.5](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.5/Spotify-Spicetify-Adblockify-1.5.5.apk)** · [Nouveautés](https://github.com/nabox31/spicetify-android-perso/releases/tag/v1.5.5) · [Guide illustré](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.5/Guide-Lecture-1.5.5.html) · [Toutes les versions](https://github.com/nabox31/spicetify-android-perso/releases)

Édition personnelle pour Android ARM64, basée sur Spotify 9.2.4.2644 et le [portage communautaire Spicetify avec Adblockify 1.5.1](https://github.com/Seregaosm66pon/morphe-patches-adblockify/releases/tag/v1.5.1). Le numéro 1.5.5 désigne cette édition indépendante de Spotify et de Spicetify.

**Cette version n’active pas Spotify Premium.** Le masquage de l’onglet agit uniquement sur la navigation. L’accès aux fonctions du catalogue dépend de Spotify.

## Installer l’APK

1. Sur Android ARM64, télécharge [Spotify-Spicetify-Adblockify-1.5.5.apk](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.5/Spotify-Spicetify-Adblockify-1.5.5.apk) (162,1 Mo).
2. Ouvre l’APK et choisis **Mettre à jour** si une version de cette édition signée avec la même clé est déjà installée. Garde l’application installée pour conserver tes réglages.

L’application du Play Store utilise une autre signature. Une désinstallation efface les données locales et les téléchargements. Vérifie tes sauvegardes et tes accès avant toute modification.

## Nouveautés de la 1.5.5

- **Barre tactile** — Touche la barre de progression ou fais glisser le curseur directement sur le lecteur compatible pour avancer ou reculer. La commande est active par défaut.
- **Précédent** — Quand le bouton est grisé, l’extension vérifie si la session Android permet de revenir au titre précédent. La commande est aussi disponible pour les fichiers personnels hors connexion.
- **Paroles** — Sur le lecteur standard, le bouton apparaît entre les deux durées quand la place le permet. Touche **Importer** pour associer un fichier JSON Spicy Lyrics, TTML ou LRC. Les paroles horodatées suivent la lecture. Touche une ligne pour rejoindre ce passage.
- **Recherche automatique** — Si des paroles manquent, active **LRCLIB** dans le panneau Paroles. La recherche est facultative et dépend des titres disponibles.

Chaque [publication](https://github.com/nabox31/spicetify-android-perso/releases) à partir de la 1.5.4 contient l’APK et ses nouveautés en français. Pour compiler toi-même, le [module MPP](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.5/Spicetify-Lecture-1.5.5.mpp) et les [instructions de compilation](COMPILATION.md) sont disponibles séparément.

## Paroles synchronisées

Touche **Paroles** entre les durées sur le lecteur standard ou ouvre **Spicetify → Paroles synchronisées**. Le nouveau raccourci prend la place du bouton de paroles lorsque Spotify expose un bouton Android reconnu. L’écran reste accessible via Spicetify si la vue native n’est pas reconnue. Désactive **Remplacer le bouton Paroles** dans les options de l’extension pour garder le bouton d’origine.

- Au premier usage, touche **LRCLIB → Activer** si tu souhaites rechercher les paroles en ligne. Lorsque le panneau est ouvert, le titre, l’artiste, le nom de l’album et la durée sont envoyés à [LRCLIB](https://lrclib.net/docs). La recherche dépend de la disponibilité des textes dans ce catalogue. Un texte sans horodatage reste fixe.
- **Importer** associe un fichier JSON au [format Spicy Lyrics](https://developers.spicylyrics.org/docs/reference/get.lyrics), TTML ou LRC en UTF-8 au titre en cours sur cet appareil. La copie locale passe avant la recherche en ligne. Les fichiers JSON ou TTML avec syllabes peuvent s’afficher mot par mot. Les chœurs, la romanisation et les traductions ne sont pas pris en charge.
- Touche une ligne pour accéder au passage si Spotify autorise le déplacement. Ajuste le décalage par titre avec les boutons de 0,25 seconde. Un appui long au centre remet le décalage à zéro.

Cette extension Android lit les fichiers JSON et TTML utilisés par [Spicy Lyrics sur ordinateur](https://github.com/Spikerko/spicy-lyrics). Elle n’utilise pas le service privé du projet. Les [conditions de Spicy Lyrics](https://github.com/Spikerko/spicy-lyrics/blob/main/docs/terms.md) encadrent séparément l’accès à leur base.

## Contrôler la lecture

**Position précise** ajoute **Lire maintenant** au menu Spicetify d’un titre et un raccourci par appui long sur le bouton aléatoire. Le panneau propose des sauts de 15 secondes et une saisie des minutes et des secondes. Désactive **Accès rapide** dans les réglages de Position précise pour retrouver le geste Shuffle+.

Ouvre **Profil → Paramètres et confidentialité → Spicetify → Lecture et file**. Shuffle+ et Play Next sont actifs par défaut. Les choix déjà enregistrés sont conservés.

| Action | Utilisation |
| --- | --- |
| Changer l’ordre de lecture | Sur une playlist, ouvre **⋯ → Spicetify → Lire dans l’ordre** ou **Mélanger cette playlist**. Dans le panneau, **Dans l’ordre** et **Aléatoire** relancent la liste ou l’album en cours depuis le début. |
| Avancer ou reculer | Ouvre le lecteur en grand. Touche la barre ou fais glisser son curseur puis relâche. Pour désactiver ce geste, coupe **Commandes sur le lecteur** dans les options de **Position précise**. |
| Revenir au titre précédent | Touche **⏮**. Le bouton actif de Spotify reste prioritaire. Si le bouton est grisé, la commande dépend de sa disponibilité dans la session multimédia Android. |
| Préparer les prochains titres | Sur un titre, choisis **⋯ → Spicetify → Ajouter à ma file**. Utilise **↑**, **↓**, **Retirer** et **Mélanger la liste**. Pour un seul titre, **Écouter juste après** l’envoie directement. |
| Envoyer la sélection | **Écouter après le titre en cours** insère la sélection en tête de la file Spotify. **Copier la suite depuis Spotify** prépare une copie de 100 titres maximum. L’envoi conserve la file existante et peut créer des doublons. |
| Masquer Premium | **Spicetify → Home and navigation → Hide Premium tab** est coché par défaut. Pour réafficher l’onglet, décoche-le et relance l’application. |

Spotify peut refuser la recherche dans un morceau, la [lecture dans un ordre choisi](https://support.spotify.com/fr/article/shuffle-play/) ou la [modification de la file](https://support.spotify.com/fr/article/play-queue/) selon le compte et le contenu. Cette édition ne change pas l’abonnement.

## Écouter hors connexion

**Catalogue Spotify.** Avec Premium, télécharge une playlist ou un album en appuyant sur **Télécharger** dans Spotify. Pour un titre seul, ajoute-le à une playlist. Sans abonnement, seuls les podcasts sont téléchargeables selon [l’aide Spotify](https://support.spotify.com/fr/article/listen-offline/).

**Fichiers personnels.** Dans **Lecture et file → Hors connexion**, touche **Importer des fichiers audio**. Les boutons **Précédent** et **Suivant** parcourent cette liste. Le sélecteur Android permet de choisir des fichiers sur l’appareil ou dans un fournisseur cloud disponible. Les copies sont privées à l’application sur cet appareil. Les listes sont conservées sur l’appareil, sans séparation par compte Spotify. Jusqu’à 20 fichiers par import, 256 Mo par fichier et 100 éléments par liste. Fermer le panneau ou changer d’onglet arrête le lecteur local. **Retirer** efface uniquement la copie. Les originaux restent à leur emplacement.

## Adblockify et personnalisation

Les thèmes, raccourcis et filtres visuels sont conservés. Les thèmes nécessitent Android 11 ou plus récent. Pour régler le [portage d’Adblockify de rxri](https://github.com/rxri/spicetify-extensions#adblockify), ouvre **Spicetify → Extensions → Spicetify Marketplace → Extensions**, puis recherche **adblockify**. Il est actif par défaut, sauf si un choix antérieur est enregistré. La tentative de saut est facultative. Le filtre expérimental **Spicetify → Ads → Block ad slot requests** peut être coupé si la lecture se comporte mal. [Guide d’activation](https://github.com/nabox31/spicetify-android-perso/releases/download/v1.5.1/Guide-Adblockify.html)

Après activation, la mise en sourdine peut affecter le volume multimédia d’autres applications. Les annonces peuvent durer jusqu’au bout. Les deux filtres visuels de **Spicetify → Ads** restent actifs par défaut.

## Vérifications et sources

Sur émulateur Android 16, la signature et l’installation en mise à jour ont été vérifiées. Avec une session simulée, les tests couvrent les barres Spotify standard et vidéo, la commande Précédent, le refus de commande, l’import d’un JSON de démonstration, la synchronisation, la sélection d’un résultat LRCLIB simulé et la remise du son après annonce ou déconnexion. Deux fichiers WAV silencieux ont permis de vérifier le retour au fichier précédent et le déplacement dans le lecteur local. Le mini-lecteur et la lecture avec un compte Spotify connecté restent à confirmer.

SHA-256 de l’APK  
`7597f3652c2f8c00ecc3c5db3f1457de54261cfe550da854f70fa52514a21229`

SHA-256 du module MPP  
`ec0151f655bb3ece56d11d54ee294f0819d67fe3c88b57d075b924b586d3b859`

[Modifications et compilation](COMPILATION.md) · [Source de base](https://github.com/Seregaosm66pon/morphe-patches-adblockify/tree/f619446144146775001df8cb93b8572404dff3b1) · [Spicetify Android](https://github.com/spicetify/morphe-patches) · [Crédits](THIRD_PARTY_NOTICES.md)

Les modifications de l’extension sont sous [GPL v3](LICENSE) avec la [notice du projet d’origine](NOTICE). Spotify et les contenus du catalogue restent la propriété de leurs ayants droit.

