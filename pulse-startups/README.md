# Pulse · New startups — flux quotidien (sans Publish)

Le site koh-nomad.app lit `pulse-startups/index.json` toutes les 10 minutes et l'affiche dans Pulse
(rubrique « New startups », koh-nomad.app/pulse). Aucun Publish Lovable nécessaire.

Règles (Tania, 16/12/2026) :
- chaque jour, 4 à 8 startups RÉCENTES (lancées dans les 48 h), vérifiées : la page Product Hunt (ou un
  autre lancement daté : Hacker News « Show HN », TechCrunch, Y Combinator) ET le site officiel doivent exister ;
- de vraies jeunes pousses : pas de géants (OpenAI, Google, Anthropic, Cloudflare…), pas de concurrent de Koh Nomad ;
- de préférence utiles aux fondateurs, freelances et nomades ; nos propres mots, jamais de texte copié, anglais ;
- éditorial, jamais payé (une startup qui veut être vue passe par Nomad Ads, toujours « Sponsored ») ;
- aucun outil payant.

Format (les plus récentes en premier, 60 max ; on garde les jours précédents) :

```json
{
  "id": "2026-12-15-nom",            // AAAA-MM-JJ-slug, unique
  "date": "2026-12-15",              // jour du lancement
  "name": "…", "tagline": "… (≤ 120)", "why": "pourquoi c'est utile pour toi (≤ 220)",
  "url": "https://site-officiel", "domain": "site.com",
  "tag": "1-2 mots", "intent": "Work | Live | Grow", "rank": 3,   // rank optionnel
  "source": { "label": "Product Hunt · #3 on 15 Dec", "href": "https://www.producthunt.com/products/…" }
}
```

Une entrée invalide est simplement ignorée par le site.
