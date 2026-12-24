# Calendrier éditorial unique (pour Muse)

**Un seul endroit pour savoir quoi poster, où et à quelle heure (heure de Bangkok).**

- Lecture rapide : [`CALENDRIER.md`](CALENDRIER.md) (jour par jour, heure par heure).
- Données : [`calendrier.json`](calendrier.json) (chaque entrée : `date`, `heure`, `canaux`, `quoi`, `source`, `statut`, `media`, `texte`).
- Canaux : TikTok, Pinterest, LinkedIn, YouTube Shorts + Pulse. **Plus d'Instagram, de Facebook ni de Threads depuis le 16/12/2026** (comptes perdus) : `build.py` bascule automatiquement chaque créneau Meta (réels → TikTok + YouTube Shorts, posts/carrousels → TikTok photo + LinkedIn + Pinterest ; stories et groupes Facebook supprimés). Les réels Metricool qui visaient Instagram apparaissent en « (ex-Instagram) » à publier sur TikTok + YouTube Shorts.

## Créneaux fixes (Bangkok)

| Heure | Quoi | Qui |
|---|---|---|
| 01:00 | Vidéo (ex-réel Instagram) : TikTok + YouTube Shorts | Muse |
| 08:30 | LinkedIn (10:30 le week-end) | Muse |
| 09:00 | Pinterest | Muse |
| 12:00 | Carrousel Pulse (TikTok photo, LinkedIn, Pinterest) | Muse |
| 15:00 | Post appli / lieux (TikTok photo, LinkedIn, Pinterest) | Muse |
| 17:00 | Vidéo TikTok | Muse |
| 18:00 | YouTube Shorts : vidéo du jour repostée | Muse |
| 19:00 | **Produit** (lancements, offres) | Muse |

Règle : **chaque canal a au moins un post chaque jour** (filet de sécurité dans build.py).

## Routine Muse

1. Chaque matin, ouvrir `CALENDRIER.md` au jour J.
2. 🟢 = publier à l'heure dite avec les médias et le texte de l'entrée (dans `calendrier.json` ou le fichier `source`).
3. ⏳ = **ne pas publier** tant que la condition du produit n'est pas remplie (lien qui marche, bon prix). Claude passe le statut en 🟢 au lancement.
4. 🛠️ = Claude produit le visuel avant la date ; s'il manque le jour J, sauter et le signaler dans l'issue 496.
5. Après chaque post, ajouter dans `suivi.json` : `"AAAA-MM-JJ HH:MM quoi": "publié"` (l'`id` de l'entrée), et noter dans `docs/equipe-ia/journal-muse.md`.
6. Règles : rien inventer, identité « Tania », jamais reposter un visuel déjà programmé dans Metricool.

## Chaîne « nouveau produit » (Claude)

Dès qu'un produit est prêt :
1. Créer `campagnes/<produit>/campagne.json` (prix, lien, date de lancement, condition, posts par canal avec décalage `j` en jours).
2. Visuels avec le gabarit Pulse validé : ajouter le contenu dans `_outils/carrousel/content_produits.py`, puis
   `CONTENT=content_produits python3 render.py <sortie> <slug>` (7 slides) et le réel (carrousel animé, ffmpeg, 1080×1920 muet).
3. Article Pulse dans le dépôt koh-nomad (même jour que le lancement).
4. `python3 calendrier/_outils/build.py` pour régénérer le calendrier, puis prévenir Muse dans l'issue 496.

Le plan à produire (fin décembre + janvier) est dans `plan-a-produire.json` (`_outils/plan.py`).

## Liens de bio avec origine (24/12)
Le site enregistre d'où vient chaque nouveau membre (`joined_via`, Radar → Members, PR koh-nomad 689). Pour que les posts « Link in bio » comptent, le lien de chaque profil doit porter son canal :
- TikTok : `https://koh-nomad.app/?utm_source=tiktok&utm_medium=social&utm_campaign=bio`
- Pinterest (profil) : `https://koh-nomad.app/?utm_source=pinterest&utm_medium=social&utm_campaign=bio`
- LinkedIn (profil + Page) : `https://koh-nomad.app/?utm_source=linkedin&utm_medium=social&utm_campaign=bio`
- YouTube (chaîne) : `https://koh-nomad.app/?utm_source=youtube&utm_medium=social&utm_campaign=bio`

build.py ajoute tout seul `utm_source=<canal>&utm_medium=social&utm_campaign=<campagne>` aux liens koh-nomad.app des textes et des liens d'épingles. Il ne touche pas aux liens qui ont déjà un utm.
