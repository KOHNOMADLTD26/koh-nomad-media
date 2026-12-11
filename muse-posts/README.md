# File de posts Muse · appli, Pulse et lieux

14 posts (1080×1350) avec mock-ups d'écrans RÉELS de koh-nomad.app (capturés le 11/12/2026).
Fichier : [`queue.json`](queue.json) · images : [`images/`](images/).

Chaque post : `n`, `date` (1 par jour, du 12/12 au 25/12), `theme` (app / pulse / place), `media`, `lien`,
`texte_instagram` (« Link in bio »), `texte_facebook` et `texte_linkedin` (lien écrit en clair), `heure_instagram`.

## Routine Muse

1. Chaque jour, poster le post dont la `date` est aujourd'hui (ou le suivant non posté).
2. Instagram (@koh.nomad) : image + `texte_instagram`, à **12 h (Bangkok)**. Metricool publie déjà ses réels à 19 h : ces 14 visuels sont nouveaux (jamais programmés dans Metricool), donc pas de doublon. 1 post Muse par jour max sur Instagram.
3. Facebook (page + groupes digital nomads où l'autopromo est permise) : image + `texte_facebook`.
4. LinkedIn : image + `texte_linkedin` tel quel (en plus de la file `linkedin/queue.json`, max 2 posts/jour).
5. Noter dans `docs/equipe-ia/journal-muse.md` (repo koh-nomad) : `Muse post #n · date · réseau · lien`.

## Règles

- Ne rien inventer (chiffres, promos, avis). Identité publique « Tania », jamais de photo d'elle ni d'enfant.
- Pas de spam dans les groupes : 1 groupe par post, répondre aux commentaires en anglais, court.
- Ne jamais reposter sur Instagram un visuel déjà programmé dans Metricool ; si Metricool a un post sur le même sujet le même jour, décaler le post Muse au lendemain.
