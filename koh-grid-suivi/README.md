# Suivi des cases KOH GRID (prospection lieux)

Même grille que l'appli (H3, `src/lib/koh-grid`), résolution 7 : une case ≈ 5 km².
Pas d'autre grille.

- `cases.json` : par ville (Bangkok, Kuala Lumpur, Koh Samui, Siem Reap, Phnom Penh),
  les cases `todo` / `started` / `done`.
- `emails-a-trouver.json` : lieux déjà dans le flux **sans e-mail**. Priorité n°1 :
  sans e-mail, aucune invitation ne peut partir.

## Qui fait quoi

1. **ChatGPT** prend la prochaine case `todo` (Bangkok d'abord), cherche sur
   OpenStreetMap les cafés, coworkings, hôtels et restos où l'on peut travailler,
   et livre un lot `places-feed/AAAA-MM-JJ-<ville>-<case>.json` avec, pour chaque lieu :
   nom, adresse, **latitude/longitude + coordinatesSourceUrl** (page openstreetmap.org/node/…)
   et **e-mail pro public** (site officiel). Pas d'e-mail = lieu à garder pour plus tard,
   il ne sert pas à la prospection. Il passe la case à `done` dans `cases.json`.
   Il complète aussi des lignes de `emails-a-trouver.json`.
2. **Claude** relit et fusionne les lots (format, doublons, HOLD).
3. **Le site fait seul la suite** : import, publication en « New on KOH NOMAD »,
   passeport + lien unique, invitation designée depuis partners@, relance J+5,
   20 e-mails/jour maximum. Le réveil horaire `.github/workflows/reveil-site.yml`
   le déclenche même sans visiteur.
