# Pulse News — flux quotidien (sans Publish)

Le site koh-nomad.app lit `pulse-news/index.json` toutes les 10 minutes et publie chaque article dans Pulse
(rubrique « News, explained », page `/guides/<slug>`). Aucun Publish Lovable nécessaire.

Règles (Tania, 11/12/2026 : « il faut vraiment être d'actu ») :
- chaque fait vérifié sur au moins une source fiable et datée (Reuters, AP, AFP, Bloomberg, FT, CNBC, BBC,
  TechCrunch, CoinDesk, BleepingComputer, sites officiels…), listée dans `sources` ;
- nos propres mots, jamais de texte copié ; anglais ; ton clair, angle « ce que ça change pour toi » (fondateurs, nomades) ;
- argent : toujours « not financial advice » ; jamais de rumeur non confirmée ;
- thèmes : business, bourse, trading, crypto, IA, cybersécurité, monde, grands acteurs (Musk, Buffett…).

Format d'un article (les plus récents en premier, 200 max) :

```json
{
  "slug": "news-2026-12-12-mot-cle",
  "published": "2026-12-12",
  "reviewed": "12 December 2026",
  "title": "…", "description": "…", "intro": "…",
  "image": "https://… (optionnel)",
  "sections": [{ "heading": "…", "paragraphs": ["…"], "links": [{ "label": "…", "href": "/guides/… ou https://…" }] }],
  "checklist": ["…"],
  "sources": [{ "label": "Média – titre", "href": "https://…" }]
}
```

Le slug commence toujours par `news-`. Un article invalide est simplement ignoré par le site.
