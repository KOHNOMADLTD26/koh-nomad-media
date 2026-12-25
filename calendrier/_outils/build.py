"""Construit le calendrier éditorial unique (heure de Bangkok).
Lit toutes les files existantes + campagnes produits + plan de janvier, écrit :
  calendrier/calendrier.json  (liste à plat, triée)
  calendrier/CALENDRIER.md    (jour par jour, heure par heure, pour Muse)
Lancer depuis la racine du dépôt :  python3 calendrier/_outils/build.py
"""
import json, glob, os, datetime as dt
D = dt.date
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, "calendrier")
DEBUT, FIN = D(2026, 12, 13), D(2027, 1, 31)
J = lambda p: json.load(open(os.path.join(ROOT, p)))
ev = []

# 16/12/2026 : plus de compte Instagram ni Facebook (accès Meta perdu). Threads (Meta) aussi.
# Chaque créneau Meta bascule vers TikTok, Pinterest, LinkedIn, YouTube Shorts ; stories et groupes Facebook disparaissent.
META = ("Instagram", "Facebook", "Threads", "Messenger")
def sans_meta(canaux):
    kept = [c for c in canaux if not any(m in c for m in META)]
    if kept:
        return kept
    joined = " ".join(canaux)
    if any(w in joined for w in ("Story", "Groupe", "Threads")):
        return None  # pas d'équivalent : créneau supprimé
    if any(w in joined for w in ("Reel", "réel", "vidéo", "Video")):
        return ["TikTok", "YouTube Shorts"]
    return ["TikTok (photo mode)", "LinkedIn", "Pinterest"]

def add(date, heure, canaux, quoi, source, statut, par="Muse", media=None, texte=None, extra=None):
    if isinstance(date, str): date = D.fromisoformat(date)
    if not (DEBUT <= date <= FIN): return
    canaux = sans_meta(canaux)
    if not canaux: return
    e = dict(date=date.isoformat(), heure=heure, canaux=canaux, quoi=quoi, source=source, statut=statut, par=par)
    if media: e["media"] = media
    if texte: e["texte"] = texte
    if extra: e.update(extra)
    tag_links(e)
    if e.get("note") and e.get("texte") and "Pinterest" in e["canaux"]:
        e["texte"] += "\n\n🔗 " + e["note"]  # le lien de l'épingle doit être visible dans Radar
    ev.append(e)

# Origine des inscriptions (24/12) : chaque lien cliquable vers le site porte son canal et sa campagne,
# lus par src/lib/member-origin.ts (joined_via). Les liens qui ont déjà un utm ne bougent pas.
import re as _re
UTM_SRC = (("LinkedIn", "linkedin"), ("Pinterest", "pinterest"), ("TikTok", "tiktok"), ("YouTube", "youtube"))
def tag_links(e):
    src = next((v for k, v in UTM_SRC if k in " ".join(e["canaux"])), None)
    if not src: return
    m = _re.search(r"campagnes/([a-z0-9-]+)/", e.get("source", ""))
    camp = m.group(1) if m else _re.sub(r"[^a-z0-9]+", "-", e.get("source", "calendrier").lower()).strip("-")[:40]
    def fix(u):
        u = u.group(0); tail = _re.search(r"[.,;:)]+$", u); end = tail.group(0) if tail else ""
        u = u[:len(u) - len(end)]
        if "utm_" in u: return u + end
        base, _, frag = u.partition("#")
        sep = "&" if "?" in base else "?"
        return f"{base}{sep}utm_source={src}&utm_medium=social&utm_campaign={camp}" + (f"#{frag}" if frag else "") + end
    for k, v in list(e.items()):
        if k in ("texte", "note", "lien", "brief") and isinstance(v, str):
            e[k] = _re.sub(r"https://(?:www\.)?koh-nomad\.app[^\s\"'<>]*", fix, v)

# 1. Metricool (publie seul, ne rien faire)
for m in J("calendrier/sources/metricool.json"):
    if m.get("media"):  # instantané complet (getScheduledPosts) : Metricool publie TikTok seul, Muse reprend la vidéo en Short
        add(m["date"], m["heure"], ["TikTok"], m["titre"], "Metricool", "programmé (auto)", par="Metricool", media=m["media"], texte=m.get("texte"))
        if m["media"][0].endswith(".mp4"):
            add(m["date"], "17:30", ["YouTube Shorts"], f"Short : {m['titre']}", "Metricool (vidéo à télécharger)", "à publier", media=m["media"],
                texte=f"{m['titre']}\n\n{m.get('texte', '')}")
    elif any(x in m["canal"] for x in META):  # Metricool ne peut plus publier sur Instagram/Facebook
        add(m["date"], m["heure"], ["TikTok", "YouTube Shorts"] if "Reel" in m["canal"] or "Instagram" == m["canal"] else [m["canal"]], f"(ex-Instagram) {m['titre']}", "Metricool", "à publier")
    else:
        add(m["date"], m["heure"], [m["canal"]], m["titre"], "Metricool", "programmé (auto)", par="Metricool")

# 2. Carrousels Pulse validés
for p in J("pulse/carrousels-pulse-dec13/planning.json"):
    add(p["date"], p["heure_bangkok"], p["reseaux"], f"Carrousel Pulse {p['slug']}", "pulse/carrousels-pulse-dec13/planning.json", p.get("statut", "à publier"),
        media=p["images"], texte=p["legende"], extra={"mot_cle_dm": p.get("mot_cle_dm")})

# 3. Passport
for p in J("passport/posts-muse-dec13/planning.json"):
    add(p["date"], p["heure_bangkok"], p["reseaux"], f"Passport · {p['type']}", "passport/posts-muse-dec13/planning.json", p.get("statut", "à publier"),
        media=p.get("fichiers"), texte=p.get("legende"))

# 4. Posts Muse appli / lieux (déplacés à 15:00 pour ne pas doubler le carrousel Pulse de 12:00)
for p in J("muse-posts/queue.json"):
    add(p["date"], "15:00", ["Instagram post", "Facebook page"], f"Muse post #{p['n']} ({p['theme']})",
        "muse-posts/queue.json", "à publier", media=p["media"], texte=p["texte_instagram"])

# 4c. File Pinterest 20:30 de Muse (après les city guides, dès le 27/12) : épingles déjà faites et jamais publiées
for p in J("pinterest/file-20h30/pins.json"):
    add(p["date"], p["heure"], ["Pinterest"], f"Épingle 20:30 : {p['title']}", "pinterest/file-20h30/pins.json", p.get("statut", "à publier"),
        media=[p["image"]], texte=f"{p['title']}\n\n{p['description']}\n\nTableau : {p['board']} · Lien : {p['link']}")

# 4b. Pinterest : épingles du jour (pinterest/AAAA-MM-JJ/pins.json) + city guides (une par jour dès le 13/12)
RAW = "https://raw.githubusercontent.com/kohnomadltd26/koh-nomad-media/main/"
HP = ["09:00", "11:00", "13:00", "15:00", "18:00", "21:00", "22:00", "23:00"]
for f in sorted(glob.glob(os.path.join(ROOT, "pinterest", "20*", "pins.json"))):
    day = os.path.basename(os.path.dirname(f))
    for i, p in enumerate(json.load(open(f))):
        add(day, HP[min(i, len(HP) - 1)], ["Pinterest"], f"Épingle : {p['title']}", f"pinterest/{day}/pins.json", p.get("statut", "à publier"),
            media=[f"{RAW}pinterest/{day}/{p['image']}"], texte=f"{p['title']}\n\n{p['description']}\n\nTableau : {p.get('board')} · Lien : {p['link']}")
for i, p in enumerate(J("pinterest/city-guides/pins.json")):
    add(DEBUT + dt.timedelta(days=i), "20:30", ["Pinterest"], f"Épingle city guide : {p['title'].split(':')[0]}", "pinterest/city-guides/pins.json", p.get("statut", "à publier"),
        media=[f"{RAW}pinterest/city-guides/{p['image']}"], texte=f"{p['title']}\n\n{p['description']}\n\nTableau : {p.get('board')} · Lien : {p['link']}")

# 5. Campagnes produits (la chaîne : chaque nouveau produit = un dossier campagnes/<slug>/)
attente = []
for f in sorted(glob.glob(os.path.join(C, "campagnes", "*", "campagne.json"))):
    c = json.load(open(f)); slug = os.path.basename(os.path.dirname(f))
    base = c.get("lancement") or c.get("lancement_prevu")
    statut = "à publier" if c.get("lancement") else "attend lancement (vérifier la condition)"
    lien = (c.get("liens") or {}).get("lien") or "⟨lien à confirmer⟩"
    if not c.get("lancement"): attente.append((c["produit"], c.get("lancement_prevu"), (c.get("condition") or "").replace("{lien}", "le lien")))
    for p in c["posts"]:
        d = D.fromisoformat(base) + dt.timedelta(days=p["j"])
        add(d, p["heure"], p["canaux"], f"{c['produit']}", f"calendrier/campagnes/{slug}/campagne.json", statut,
            media=p.get("media"), texte=p["texte"].replace("{lien}", lien), extra={k: p[k] for k in ("mot_cle_dm", "musique", "note") if k in p})

# 6. Créneaux récurrents (remplis chaque jour par Muse depuis les files)
LI_Q = {q['n']: q for q in J("linkedin/queue.json")}
LI_PICKS = [106, 108, 110, 112, 113, 114, 115, 117, 118, 120, 121, 128, 133]
d = DEBUT
while d <= FIN:
    if d.weekday() < 5 and not any(e["date"] == d.isoformat() and "LinkedIn" in " ".join(e["canaux"]) for e in ev):  # LinkedIn : jours ouvrés seulement (README)
        if False and LI_PICKS:  # retiré 26/12 : ces posts de la file sont déjà sortis (Muse avance dans queue.json)  # dès le 27/12 : post précis de la file (evergreen), plus de « post suivant »
            q = LI_Q[LI_PICKS.pop(0)]
            add(d, "08:30" if d.weekday() < 5 else "10:30", ["LinkedIn"], f"LinkedIn #{q['n']} (file)", "linkedin/queue.json", "à publier", media=q["media"], texte=q["texte_linkedin"])
        else:
            add(d, "08:30" if d.weekday() < 5 else "10:30", ["LinkedIn"], "Post suivant de linkedin/queue.json", "linkedin/queue.json", "à publier")
    d += dt.timedelta(days=1)

# 7. Plan à produire (Claude) : fin décembre + janvier
for p in J("calendrier/plan-a-produire.json"):
    add(p["date"], p["heure"], p["canaux"], p["quoi"], "calendrier/plan-a-produire.json", p.get("statut", "à produire (Claude)"), par="Claude → Muse",
        texte=p.get("brief"))

# 8. Filet de sécurité : chaque canal a au moins un post chaque jour
d = DEBUT
while d <= FIN:
    day = [e for e in ev if e["date"] == d.isoformat()]
    has = lambda w: any(w in " ".join(e["canaux"]) for e in day)
    reel = any("Reel" in " ".join(e["canaux"]) for e in day)
    if not has("YouTube"):
        if reel:
            add(d, "18:00", ["YouTube Shorts"], "Reposter la vidéo TikTok du jour en Short", "règle", "à publier")
        else:
            add(d, "18:00", ["YouTube Shorts"], "Short : carrousel de 12:00 animé", "règle", "à produire (Claude)", par="Claude → Muse")
    if not has("TikTok"):
        add(d, "17:00", ["TikTok"], "Vidéo courte : carrousel de 12:00 animé (lien Pulse en bio)", "règle", "à produire (Claude)", par="Claude → Muse")
    if not has("Pinterest"):
        add(d, "09:00", ["Pinterest"], "Épingle : couverture du carrousel du jour (lien Pulse)", "règle", "à publier")
    d += dt.timedelta(days=1)

# Suivi : Muse écrit {"AAAA-MM-JJ HH:MM quoi": "publié"} dans suivi.json
suivi = json.load(open(os.path.join(C, "suivi.json"))) if os.path.exists(os.path.join(C, "suivi.json")) else {}
for e in ev:
    k = f"{e['date']} {e['heure']} {e['quoi']}"
    e["id"] = k
    if k in suivi: e["statut"] = suivi[k]

ev.sort(key=lambda e: (e["date"], e["heure"]))
json.dump(ev, open(os.path.join(C, "calendrier.json"), "w"), ensure_ascii=False, indent=1)

JOURS = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"]
ICON = {"programmé (auto)": "🤖", "à publier": "🟢", "à produire (Claude)": "🛠️"}
out = ["# Calendrier éditorial Koh Nomad (heure de Bangkok)", "",
       "Généré par `calendrier/_outils/build.py`. Ne pas modifier à la main : modifier les files sources puis relancer.", "",
       "🤖 Metricool publie seul · 🟢 Muse publie · ⏳ attend le lancement du produit · 🛠️ Claude doit produire le visuel", ""]
if attente:
    out += ["## Produits en attente de lancement", ""] + [f"- **{p}** (prévu {d}) : {c}" for p, d, c in attente] + [""]
cur = None
for e in ev:
    if e["date"] != cur:
        cur = e["date"]; dd = D.fromisoformat(cur)
        out += ["", f"## {JOURS[dd.weekday()]} {dd.strftime('%d/%m/%Y')}", "", "| Heure | Canaux | Quoi | Source | |", "|---|---|---|---|---|"]
    ic = ICON.get(e["statut"], "⏳" if "attend" in e["statut"] else ("✅" if e["statut"] == "publié" else "🟢"))
    out.append(f"| {e['heure']} | {', '.join(e['canaux'])} | {e['quoi']} | `{e['source']}` | {ic} |")
open(os.path.join(C, "CALENDRIER.md"), "w").write("\n".join(out) + "\n")
print(len(ev), "entrées")

# Vue téléphone (index.html) : publiée en page privée pour Tania
import html as H
data = json.dumps([{k: e[k] for k in ("date", "heure", "canaux", "quoi", "statut", "par")} for e in ev], ensure_ascii=False).replace("</", "<\\/")
page = open(os.path.join(C, "_outils", "vue.html")).read().replace("/*DATA*/[]", data)
open(os.path.join(C, "index.html"), "w").write(page)

# Inside KOH NOMAD (archive publique dans Pulse) : se met à jour avec le calendrier
import subprocess as _sp
_sp.run(["python3", os.path.join(os.path.dirname(C), "inside", "build.py")], check=False)
