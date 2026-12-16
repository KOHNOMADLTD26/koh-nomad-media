#!/usr/bin/env python3
"""Inside KOH NOMAD : archive publique de tout ce que nous avons posté (réels, carrousels, posts,
stories, épingles) + nos nouveautés, lue en direct par Pulse et l'accueil du site (sans Publish).

Sources (montages finis uniquement, jamais de rushs ni de photos personnelles) :
- dossiers datés AAAA-MM-JJ/ (réel, réel 21h, carrousel, stories) + légendes inside/sources/legendes/semaine*.json
- autres légendes inside/sources/legendes/*.json (séries, journal, leçons, Black Friday, Travel Club...)
- inside/sources/legendes/metricool.json (réels programmés)
- pinterest/*/pins.json
- calendrier/calendrier.json (tout ce qui est programmé à partir du 13/12 : TikTok, Pinterest, LinkedIn, Pulse...)
- inside/sources/extra.json (ajouts à la main : nouveautés, lancements)

Sortie : inside/index.json (+ inside/posters/ pour les vidéos). Le site n'affiche que les posts datés
d'aujourd'hui ou avant : on peut donc ajouter des posts futurs, ils apparaîtront le bon jour.
Relancé automatiquement à la fin de calendrier/_outils/build.py.

Usage : python3 inside/build.py
"""
import glob
import hashlib
import json
import os
import re
import subprocess
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "inside")
LEG = os.path.join(HERE, "sources", "legendes")
RAW = "https://raw.githubusercontent.com/kohnomadltd26/koh-nomad-media/main/"
MEDIA_EXT = (".jpg", ".jpeg", ".png", ".webp", ".mp4")
# Jamais : rushs, références, bibliothèque brute, documents.
BLOCKED = ("rushs/", "bibliotheque/", "docs/", "inside/", "calendrier/_outils/", "places-feed/")
# Jamais de légende qui parle de son enfant ou de l'ancien alter.
SENSITIVE = re.compile(r"\b(my son|my daughter|my baby|my kid|my child|toddler|elias)\b", re.I)

os.chdir(ROOT)

# ---------- index des fichiers du dépôt ----------
ALL = []
for dp, dn, fn in os.walk("."):
    dn[:] = [d for d in dn if not d.startswith(".")]
    for f in fn:
        p = os.path.relpath(os.path.join(dp, f), ".")
        if p.lower().endswith(MEDIA_EXT) and not p.startswith(BLOCKED):
            ALL.append(p)
ALLSET = set(ALL)
BYBASE = {}
for p in ALL:
    BYBASE.setdefault(os.path.splitext(os.path.basename(p))[0], []).append(p)


def resolve(name, hints=()):
    if not name or not isinstance(name, str):
        return None
    name = name.strip().lstrip("./")
    if name.startswith(RAW):
        name = name[len(RAW):]
    if name.startswith("http"):
        return None
    cands = [name] + [os.path.join(h, name) for h in hints if h]
    for c in cands:
        for ext in ("",) + MEDIA_EXT:
            if c + ext in ALLSET:
                return c + ext
    base = os.path.splitext(os.path.basename(name))[0]
    hits = [p for p in BYBASE.get(base, []) if not p.endswith("-m.mp4")]
    for h in hints:
        for p in hits:
            if h and p.startswith(h.rstrip("/") + "/"):
                return p
    return hits[0] if len(hits) == 1 else None


# ---------- légendes ----------
def clean_caption(t):
    if not t:
        return ""
    t = t.replace("\r", "")
    lines = []
    for ln in t.split("\n"):
        s = ln.strip()
        if re.fullmatch(r"(#\S+\s*)+", s):
            continue  # ligne de hashtags
        if re.search(r"@koh\.nomad|follow us|follow for", s, re.I):
            continue  # Instagram n'existe plus
        if re.match(r"^(Tableau|Lien|Board|Mot-clé|DM)\s*:", s):
            continue
        s = re.sub(r"(→\s*)?link in (our )?bio", "koh-nomad.app", s, flags=re.I)
        s = re.sub(r"\bDM (us )?[\"“]?[A-Z]{2,}[\"”]?", "visit koh-nomad.app", s)
        lines.append(s)
    out = "\n".join(lines)
    out = re.sub(r"\n{3,}", "\n\n", out).strip()
    return out[:2200]


def tags_of(t):
    return sorted(set(m.lower() for m in re.findall(r"#(\w{2,30})", t or "")))[:8]


def link_of(t):
    m = re.search(r"https://koh-nomad\.app[^\s)\"']*", t or "")
    return m.group(0).rstrip(".,") if m else None


CITY_RX = [
    ("Bangkok", r"bangkok|\bbkk\b|chao phraya|thailand(?!.*samui)"),
    ("Kuala Lumpur", r"kuala lumpur|\bkl\b|petronas|klcc|malaysia|kopitiam"),
    ("Koh Samui", r"samui|\busm\b"),
    ("Siem Reap", r"siem reap|angkor"),
    ("Phnom Penh", r"phnom penh"),
]


def cities_of(text):
    t = text.lower()
    return [c for c, rx in CITY_RX if re.search(rx, t)]


THEMES = [
    ("Shop", r"€|e-?book|planner|travel club|black friday|cyber monday|gift|shop|boarding pass|city guide|workbook|collection|hoodie|tote"),
    ("Work spots", r"caf[eé]|coworking|wifi|desk|office|laptop|ou-travailler|spots?-|where to work|work from"),
    ("Founder", r"founder|journal|journey|solo|lesson|lecon|build(ing)? in public|episode|entrepreneur|rules"),
    ("News", r"\bnews\b|pulse|startup|\bai\b|markets?|breach|nasdaq|openai|gemini"),
    ("City life", r"local|morning|temple|street|market|sunset|island|beach|food|scenes|city"),
]


def theme_of(text):
    t = text.lower()
    for name, rx in THEMES:
        if re.search(rx, t):
            return name
    return "Nomad life"


# ---------- dimensions + posters ----------
_dims = {}


def dims(p):
    if p in _dims:
        return _dims[p]
    try:
        if p.endswith(".mp4"):
            o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True, timeout=30).stdout
            w, h = (int(x) for x in o.strip().split(",")[:2])
        else:
            from PIL import Image
            with Image.open(p) as im:
                w, h = im.size
    except Exception:
        w, h = 1080, 1350
    _dims[p] = (w, h)
    return w, h


os.makedirs(os.path.join(HERE, "posters"), exist_ok=True)


def poster(p):
    if not p.endswith(".mp4"):
        return None
    out = os.path.join("inside", "posters", hashlib.sha1(p.encode()).hexdigest()[:16] + ".jpg")
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.8", "-i", p, "-frames:v", "1",
                        "-vf", "scale=540:-2", "-q:v", "6", out], timeout=60)
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-frames:v", "1",
                            "-vf", "scale=540:-2", "-q:v", "6", out], timeout=60)
    return out if os.path.exists(out) else None


# ---------- collecte ----------
POSTS = {}   # clé = premier média
STORIES = []


def hour_of(s):
    m = re.search(r"(\d{1,2})h", s or "")
    return f"{int(m.group(1)):02d}:00" if m else None


def add_post(d, kind, media, caption="", source="", time=None, network=None, series=None, link=None, title=None):
    media = [m for m in media if m]
    if not media or not re.fullmatch(r"20\d\d-\d\d-\d\d", d or ""):
        return
    cap_raw = caption or ""
    if SENSITIVE.search(cap_raw) or SENSITIVE.search(title or ""):
        return
    key = media[0]
    cap = clean_caption(cap_raw)
    old = POSTS.get(key)
    if old:  # même média vu ailleurs : garder la date la plus ancienne, compléter la légende
        if d < old["date"]:
            old["date"] = d
        if not old["caption"] and cap:
            old["caption"] = cap
        if network and network not in old["networks"]:
            old["networks"].append(network)
        return
    if kind == "carousel" and len(media) == 1:
        kind = "reel" if media[0].endswith(".mp4") else "post"
    if kind in ("reel",) and not media[0].endswith(".mp4"):
        kind = "post"
    text = " ".join([cap_raw, title or "", " ".join(media), series or ""])
    # le thème se lit sur le sujet (titre + 2 premières lignes + chemin), pas sur l'appel à l'action
    head = " ".join([title or "", " ".join(cap.split("\n")[:2]), media[0], series or "", source])
    w, h = dims(media[0])
    POSTS[key] = {
        "date": d,
        "time": time,
        "type": kind,
        "title": (title or first_line(cap))[:140],
        "caption": cap,
        "media": media[:12],
        "poster": poster(media[0]),
        "ratio": round(w / h, 3) if h else 0.8,
        "theme": theme_of(head),
        "cities": cities_of(text),
        "tags": tags_of(cap_raw),
        "networks": [network] if network else [],
        "series": series,
        "link": link or link_of(cap_raw),
        "source": source,
    }


def first_line(cap):
    for ln in (cap or "").split("\n"):
        s = re.sub(r"^[^\w\d€$]+", "", ln).strip()
        if len(s) > 3:
            return s
    return ""


STORY_TOPIC = {
    "citation": "Quotes", "spot-du-jour": "Spot of the day", "astuce": "Tips", "question": "Ask us",
    "produit": "Shop", "appli": "The app", "ambiance": "Mood",
}


def add_story(d, path, topic=None, caption=""):
    if not path or not re.fullmatch(r"20\d\d-\d\d-\d\d", d or ""):
        return
    STORIES.append({"date": d, "media": path, "poster": poster(path), "topic": topic or "Stories",
                    "cities": cities_of(path + " " + (caption or "")), "caption": clean_caption(caption)[:300]})


def dated_stories(d):
    folder = os.path.join(d, "stories")
    if not os.path.isdir(folder):
        return
    files = sorted(os.listdir(folder))
    names = set(files)
    for f in files:
        if not f.endswith(".jpg"):
            continue
        stem = f[:-4]
        if stem.endswith("-auto") and stem[:-5] + ".jpg" in names:
            continue  # même story, version auto
        m = re.match(r"story-(\d+h)-(.+?)(-auto)?$", stem)
        topic = STORY_TOPIC.get(m.group(2), "Stories") if m else "Stories"
        add_story(d, os.path.join(folder, f), topic)


# 1) dossiers datés + légendes des semaines
week = {}
for f in sorted(glob.glob(os.path.join(LEG, "semaine*.json"))):
    week.update(json.load(open(f)))
for d in sorted(x for x in os.listdir(".") if re.fullmatch(r"20\d\d-\d\d-\d\d", x)):
    leg = week.get(d, {})
    if os.path.exists(os.path.join(d, "reel.mp4")):
        add_post(d, "reel", [os.path.join(d, "reel.mp4")], leg.get("reel", ""), "daily", "17:00", "instagram")
    car = sorted(glob.glob(os.path.join(d, "carrousel-[0-9][0-9].jpg")))
    if car:
        add_post(d, "carousel", car, leg.get("carrousel", ""), "daily", "12:00", "instagram")
    r21 = os.path.join(d, "reel-21h", "reel-21h.mp4")
    if os.path.exists(r21):
        add_post(d, "reel", [r21], leg.get("reel21h", ""), "daily", "21:00", "instagram")
    dated_stories(d)

# 2) autres légendes (formats variés) : on cherche tout objet avec un ou des fichiers
HINT = {
    "local-mornings": ["local-mornings"], "travel-club": ["travel-club"], "black-friday": ["black-friday"],
    "journal": ["journal-founder"], "lecons": ["lecons-entrepreneur"], "local-life": ["local-life"],
    "ou-travailler": ["ou-travailler"], "series": ["series"], "ses-contenus": ["ses-visuels", "formats2"],
    "specials": ["specials"], "spots-hebdo": ["spots-hebdo"], "journey": ["journey"],
}


def kind_from(t, media):
    t = (t or "").lower()
    if "story" in t:
        return "story"
    if "carrousel" in t or "carousel" in t or len(media) > 1:
        return "carousel"
    if "reel" in t or (media and media[0].endswith(".mp4")):
        return "reel"
    return "post"


def walk(obj, d, hints, src, label=""):
    if isinstance(obj, list):
        for x in obj:
            walk(x, d, hints, src, label)
        return
    if not isinstance(obj, dict):
        return
    t = str(obj.get("type", "")) + " " + label
    h = list(hints)
    if obj.get("dossier"):
        h.insert(0, obj["dossier"])
    files = []
    if obj.get("files"):
        files = [resolve(x, h) for x in obj["files"]]
    elif obj.get("file"):
        files = [resolve(obj["file"], h)]
    elif obj.get("photo"):
        files = [resolve("photo-" + str(obj["photo"]), h)]
    files = [x for x in files if x]
    cap = obj.get("legende") or obj.get("caption") or ""
    if obj.get("story_avant"):
        add_story(d, resolve(obj["story_avant"], h), "Stories", cap)
    for s in obj.get("stories") or []:
        add_story(d, resolve(s if isinstance(s, str) else s.get("file"), h), "Behind the scenes")
    if files:
        k = kind_from(t, files)
        if k == "story":
            for x in files:
                add_story(d, x, "Stories", cap)
        else:
            add_post(d, k, files, cap, src, hour_of(t), "instagram", obj.get("serie"))
        return
    for k, v in obj.items():
        if isinstance(v, (dict, list)) and k not in ("files", "stories"):
            walk(v, d, hints, src, label + " " + k)


for f in sorted(glob.glob(os.path.join(LEG, "*.json"))):
    stem = os.path.basename(f).replace("-legendes.json", "").replace(".json", "")
    if stem.startswith("semaine") or stem == "metricool":
        continue
    data = json.load(open(f))
    if isinstance(data, dict):
        for d, v in data.items():
            walk(v, d, HINT.get(stem, []), stem)

# 3) réels Metricool (légende retrouvée si le même fichier est légendé ailleurs)
mc = os.path.join(LEG, "metricool.json")
if os.path.exists(mc):
    for it in json.load(open(mc)):
        p = resolve(it.get("file"))
        if p:
            add_post(it["date"][:10], "reel", [p], "", "metricool", it["date"][11:16], "instagram")

# 4) épingles Pinterest
for f in sorted(glob.glob("pinterest/*/pins.json")):
    folder = os.path.dirname(f)
    m = re.search(r"(20\d\d-\d\d-\d\d)", folder)
    for it in json.load(open(f)):
        d = it.get("date") or (m.group(1) if m else None)
        if not d:
            continue
        p = resolve(it.get("image"), [folder])
        cap = (it.get("title", "") + "\n\n" + it.get("description", "")).strip()
        add_post(d, "pin", [p], cap, "pinterest", "09:00", "pinterest", link=it.get("link"), title=it.get("title"))

# 5) calendrier éditorial (tout ce qui est programmé depuis le 13/12, tous canaux)
NET = {"tiktok": "tiktok", "pinterest": "pinterest", "linkedin": "linkedin", "youtube": "youtube",
       "instagram": "instagram", "facebook": "facebook", "threads": "threads", "pulse": "pulse"}
cal = "calendrier/calendrier.json"
if os.path.exists(cal):
    for e in json.load(open(cal)):
        media = [resolve(u) for u in e.get("media") or []]
        media = [x for x in media if x]
        if not media:
            continue
        quoi = e.get("quoi", "")
        nets = [NET[c.lower().split()[0]] for c in e.get("canaux", []) if c.lower().split()[0] in NET]
        q = quoi.lower()
        if "story" in q or "stories" in q:
            for x in media:
                add_story(e["date"], x, "Stories", e.get("texte", ""))
            continue
        kind = "pin" if nets == ["pinterest"] else kind_from(q, media)
        title = re.sub(r"^[^:]{0,30}:\s*", "", quoi) if ":" in quoi[:32] else None
        add_post(e["date"], kind, media, e.get("texte", ""), "calendar", e.get("heure"),
                 nets[0] if nets else None, link=link_of(e.get("texte", "")), title=title)
        if media[0] in POSTS:
            for n in nets[1:]:
                if n not in POSTS[media[0]]["networks"]:
                    POSTS[media[0]]["networks"].append(n)

# 5b) posts Muse (LinkedIn) + carrousels Pulse sans légende JSON + réels restants
mq = "muse-posts/queue.json"
if os.path.exists(mq):
    for it in json.load(open(mq)):
        media = [resolve(u) for u in it.get("media") or []]
        add_post(it.get("date", ""), "carousel" if len(media) > 1 else "post", media,
                 it.get("texte_linkedin") or it.get("texte_instagram") or "", "muse", "15:00", "linkedin", link=it.get("lien"))

leg_md = "pulse/carrousels-muse/LEGENDES.md"
if os.path.exists(leg_md):
    txt = open(leg_md).read()
    for m in re.finditer(r"^## (\S+)[^\n]*\n(.*?)(?=^## |\Z)", txt, re.S | re.M):
        folder = os.path.join("pulse/carrousels-muse", m.group(1))
        slides = sorted(glob.glob(os.path.join(folder, "slide-*.jpg")))
        add_post("2026-12-12", "carousel", slides, m.group(2), "pulse-carrousels", "12:00", "instagram")

for prefix, d, cap in [
    ("carrousels/dec09/bkk-", "2026-12-09", "Bangkok: where to work this week."),
    ("carrousels/dec09/kl-", "2026-12-09", "Kuala Lumpur: where to work this week."),
    ("pulse/pulse-market-carrousel/slide-v2-", "2026-12-12",
     "Pulse Market: what nomads read, save and share, live like a stock market. Free on koh-nomad.app/pulse"),
]:
    add_post(d, "carousel", sorted(glob.glob(prefix + "*.jpg")), cap, "carrousels", "12:00", "instagram")

FIXED_DATE = {"merry-christmas": "2026-12-25", "nomad-christmas": "2026-12-24", "2027-new-cities": "2027-01-01"}
for f in sorted(glob.glob("videos-reels/*.mp4")):
    if f in POSTS:
        continue
    stem = os.path.basename(f)[:-4]
    d = FIXED_DATE.get(stem) or subprocess.run(["git", "log", "--diff-filter=A", "--format=%as", "--", f],
                                               capture_output=True, text=True).stdout.split()[-1:]
    d = d if isinstance(d, str) else (d[0] if d else None)
    title = stem.replace("-", " ").strip().capitalize()
    add_post(d, "reel", [f], title, "videos-reels", "19:00", "instagram", title=title)

# 6) ajouts à la main (nouveautés, lancements)
extra = os.path.join(HERE, "sources", "extra.json")
if os.path.exists(extra):
    for it in json.load(open(extra)):
        media = [resolve(x) for x in it.get("media", [])]
        add_post(it["date"], it.get("type", "post"), media, it.get("caption", ""), "news", it.get("time"),
                 None, it.get("series"), it.get("link"), it.get("title"))
        if it.get("news") and media and media[0] in POSTS:
            POSTS[media[0]]["theme"] = "Koh Nomad news"

# nos nouveautés (lancements, villes, coulisses) = rubrique « Koh Nomad news »
NEWS_RX = re.compile(r"founding-nomad|next-stop-cambodia|2027-new-cities|siem-reap-why|siem-reap-help|build-log|campagnes/|journey/ep|pulse-market")
for p in POSTS.values():
    if NEWS_RX.search(" ".join(p["media"])):
        p["theme"] = "Koh Nomad news"

# ---------- sortie ----------
posts = sorted(POSTS.values(), key=lambda p: (p["date"], p["time"] or "00:00"), reverse=True)
seen = set()
for p in posts:
    base = re.sub(r"[^a-z0-9]+", "-", (p["date"] + "-" + p["type"] + "-" + (p["title"] or p["media"][0])).lower())[:80].strip("-")
    pid, n = base, 2
    while pid in seen:
        pid, n = f"{base}-{n}", n + 1
    seen.add(pid)
    p["id"] = pid
    if not p["series"]:
        del p["series"]
    if not p["link"]:
        del p["link"]
    if not p["time"]:
        del p["time"]
    if not p["poster"]:
        del p["poster"]

# Stories à la une : par sujet + par ville, 40 dernières par bulle
uniq = {}
for s in STORIES:
    uniq.setdefault(s["media"], s)
stories = sorted(uniq.values(), key=lambda s: s["date"], reverse=True)
groups = {}
for s in stories:
    groups.setdefault(s["topic"], []).append(s)
    for c in s["cities"]:
        groups.setdefault(c, []).append(s)
# les réels et carrousels d'une ville nourrissent aussi sa bulle
for p in posts:
    for c in p["cities"]:
        if p["type"] in ("reel", "carousel", "post"):
            groups.setdefault(c, []).append({"date": p["date"], "media": p["media"][0], "poster": p.get("poster"),
                                             "caption": p["title"], "post": p["id"]})
for p in posts:
    if p["theme"] == "Koh Nomad news":
        groups.setdefault("Koh Nomad news", []).append({"date": p["date"], "media": p["media"][0], "poster": p.get("poster"),
                                                         "caption": p["title"], "post": p["id"]})
ORDER = ["Koh Nomad news", "Bangkok", "Kuala Lumpur", "Koh Samui", "Siem Reap", "Phnom Penh", "Spot of the day",
         "Tips", "Quotes", "The app", "Shop", "Ask us", "Mood", "Behind the scenes", "Stories"]
SHORT = {"Koh Nomad news": "Our news", "Kuala Lumpur": "KL", "Spot of the day": "Spots", "Behind the scenes": "Behind", "Phnom Penh": "Phnom Penh"}
highlights = []
for name in sorted(groups, key=lambda g: ORDER.index(g) if g in ORDER else 99):
    items = sorted(groups[name], key=lambda s: s["date"], reverse=True)[:60]
    hid = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    clean = []
    for s in items:
        it = {"date": s["date"], "media": s["media"]}
        if s.get("poster"):
            it["poster"] = s["poster"]
        if s.get("caption"):
            it["caption"] = s["caption"]
        if s.get("post"):
            it["post"] = s["post"]
        clean.append(it)
    # couverture : une vraie story (format vertical) plutôt qu'une couverture de carrousel
    cover = next((c for c in clean if "post" not in c), clean[0])
    highlights.append({"id": hid, "title": SHORT.get(name, name), "cover": cover.get("poster") or cover["media"], "items": clean})

out = {
    "version": 1,
    "updated": date.today().isoformat(),
    "base": RAW,
    "posts": posts,
    "highlights": highlights,
}
with open(os.path.join(HERE, "index.json"), "w") as fh:
    json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
from collections import Counter
print(len(posts), "posts", dict(Counter(p["type"] for p in posts)), "·", len(stories), "stories ·",
      len(highlights), "bulles ·", os.path.getsize(os.path.join(HERE, "index.json")) // 1024, "Ko")
