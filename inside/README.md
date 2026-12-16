# Inside KOH NOMAD

Archive publique de tout ce que nous avons posté (réels, carrousels, posts, stories, épingles) + nos nouveautés.
Lue en direct par Pulse (koh-nomad.app/guides, rubrique « Inside KOH NOMAD ») et l'accueil du site, sans Publish.

- `index.json` : généré par `python3 inside/build.py` (relancé automatiquement à la fin de `calendrier/_outils/build.py`).
- Le site n'affiche que les posts datés d'aujourd'hui ou avant (heure de Bangkok) : un post futur apparaît le bon jour.
- Nouveauté ou lancement à mettre en avant : ajouter une entrée dans `sources/extra.json` (`"news": true`) puis relancer.
- Légendes historiques : `sources/legendes/` (copie des fichiers de programmation).
- JAMAIS de rushs, ni de photo d'elle, ni de mention de son enfant (filtre dans build.py).
