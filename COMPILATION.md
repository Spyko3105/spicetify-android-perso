# Construire le module Lecture et file

Les [modifications de la version 1.5.5](lecture-1.5.5.patch) s’appliquent aux [sources du portage communautaire 1.5.1](https://github.com/Seregaosm66pon/morphe-patches-adblockify/tree/f619446144146775001df8cb93b8572404dff3b1). Elles ajoutent le panneau en français, les commandes d’ordre et d’ajout à la file, l’import de fichiers audio par Android et le lecteur hors connexion, Position précise, les gestes sur la barre native, le retour au titre précédent via la session Android et les paroles synchronisées avec import JSON Spicy Lyrics, TTML ou LRC. Date de modification du portage pour cette édition, 28 décembre 2026.

Depuis la racine de ce dépôt, avec Git, Python 3, JDK 21, Android SDK Platform 35 et Build Tools 36.0.0, prépare le code du portage.

```sh
git clone --branch v1.5.1 --depth 1 https://github.com/Seregaosm66pon/morphe-patches-adblockify.git port
git -C port rev-parse HEAD
git -C port apply --check ../lecture-1.5.5.patch
git -C port apply ../lecture-1.5.5.patch
```

La révision doit être `f619446144146775001df8cb93b8572404dff3b1`. À côté de [build_bundle.py](build_bundle.py), place les trois dépendances suivantes. Le script contrôle leurs empreintes SHA-256.

- [patches-1.5.1.mpp](https://github.com/Seregaosm66pon/morphe-patches-adblockify/releases/download/v1.5.1/patches-1.5.1.mpp)
- [rxjava-3.1.10.jar](https://repo.maven.apache.org/maven2/io/reactivex/rxjava3/rxjava/3.1.10/rxjava-3.1.10.jar)
- [reactive-streams-1.0.4.jar](https://repo.maven.apache.org/maven2/org/reactivestreams/reactive-streams/1.0.4/reactive-streams-1.0.4.jar)

Lance le script avec les chemins de ton SDK Android et du dossier bin du JDK. Exemple pour PowerShell si les deux variables d’environnement sont définies.

```powershell
python build_bundle.py port patches-1.5.1.mpp "$env:ANDROID_HOME" "$env:JAVA_HOME\bin"
```

Le script compile les sources de l’extension avec javac puis D8 et remplace uniquement `extensions/spotify.mpe` dans une copie du paquet. Le résultat est `playback.mpp`, renommé `Spicetify-Lecture-1.5.5.mpp` lors de la publication. Le reste du portage reste à la version 1.5.1.

Pour installer le module sur une copie compatible que tu es autorisé à modifier, utilise [Morphe Desktop 2.9.0](https://github.com/MorpheApp/morphe-desktop/releases/tag/v2.9.0) avec Spotify Android ARM64 9.2.4.2644, build 148916300. Cette édition sélectionne uniquement les sept patchs suivants.

- Spicetify extensions
- Theme colors
- Pin shortcuts on Home
- Hide Home and Browse ads
- Hide player ad cards
- Hide Premium tab
- Block ad slot requests (expérimental)

L’APK final doit être aligné et signé avec ta propre clé. Conserve-la pour tes prochaines mises à jour. Une compilation signée avec une autre clé ne peut pas remplacer une installation existante. Les outils de signature privés ne font pas partie des sources du module.
