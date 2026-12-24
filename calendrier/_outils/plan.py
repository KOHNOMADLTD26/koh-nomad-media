"""Génère plan-a-produire.json : ce que Claude doit produire (fin décembre + janvier).
Visuels = gabarit carrousel Pulse validé (_outils/carrousel/), réel = carrousel animé (ffmpeg)."""
import json, datetime as dt
D=dt.date; P=[]
def add(d,h,canaux,quoi,brief): P.append(dict(date=d.isoformat(),heure=h,canaux=canaux,quoi=quoi,brief=brief))
IG12=["Instagram carrousel","Facebook page","TikTok (photo mode)","Threads"]
REEL=["Instagram Reel","TikTok","Facebook Reel","YouTube Shorts"]
STORY=["Instagram Story","Facebook Story"]
DEC={22:("Siem Reap J-13","Compte à rebours Cambodge : pourquoi Siem Reap, e-visa, coût de vie (sources citées)."),
 23:("Pulse news de la semaine","Actu IA/startups/nomades de la semaine, sources citées, CTA koh-nomad.app/pulse."),
 24:("Gift guide nomade","Idées cadeaux : Planner 2027 (19 €), e-books 9,99 €, Founding Nomad. Prix réels du site seulement."),
 25:("Merry Christmas : tout ce qui est gratuit","Passport gratuit, top 10 city guides gratuits, carte des cafés, cours gratuits."),
 26:("Koh Nomad 2026 en chiffres","Bilan de l'année avec chiffres RÉELS (Radar/Stripe/Product Hunt), rien d'inventé."),
 27:("Mind & money : se reposer sans culpabiliser","Santé mentale des entrepreneurs, CTA 100 Days to Change Your Life."),
 28:("Plan 2027 en 5 étapes","CTA The Digital Nomad Planner 2027 (19 €)."),
 29:("Where to work in Bangkok : top 3","3 lieux du top 10 Bangkok (vrais lieux de la plateforme), CTA top 10 gratuit."),
 30:("Founding Nomad : derniers jours","Variante du carrousel Founding Nomad, offre close le 31/12."),
 31:("Departures 2027","Tableau d'aéroport : Siem Reap 4/01, Phnom Penh 12/01, Da Nang ON TIME.")}
for k in (24,25,26,27,28,29,30,31): DEC.pop(k)  # produits : campagnes/fetes
for day,(q,b) in DEC.items():
    d=D(2026,12,day); add(d,"12:00",IG12,q,b); add(d,"09:00",["Pinterest"],f"Épingle : {q}","Couverture du carrousel du jour, lien Pulse ou produit.")
    if day in (24,26,28,31): add(d,"17:00",REEL,f"Réel : {q}","Carrousel du jour animé, son tendance ajouté par Muse.")
def ville(d):
    if d<=D(2027,1,3): return "2027"
    if d<=D(2027,1,11): return "Siem Reap"
    if d<=D(2027,1,18): return "Phnom Penh"
    if d<=D(2027,1,25): return "Bangkok" if d.weekday()%2==0 else "Kuala Lumpur"
    return "Koh Samui"
THEME=[("City Pulse : {v}","Visa, coût de vie, quartiers pour travailler à {v} (sources officielles citées)."),
 ("Pulse news de la semaine","Actu de la semaine (IA, startups, voyage, nomades), sources citées."),
 ("Where to work in {v} : top 3","3 lieux du top 10 de {v} (vrais lieux), CTA top 10 gratuit / guide complet 3,99 €."),
 ("Lieu certifié de la semaine ({v})","Un vrai lieu certifié de la plateforme : photo, wifi, prises, offre Koh Nomad si elle existe."),
 ("Passport : fonction de la semaine","Une fonction du Passport gratuit (tampons, tableau des départs, liens), CTA PASSPORT."),
 ("Mind & money","Santé mentale / santé financière des entrepreneurs, CTA e-book lié."),
 ("Pulse Debate","Question à 2 camps tirée de src/lib/pulse-debates.ts, CTA voter sur Pulse.")]
d=D(2027,2,1)  # janvier produit (campagnes/janvier-lot1 et lot2)
while d<=D(2027,1,31):
    v=ville(d); q,b=THEME[d.weekday()]
    if d==D(2027,1,1): q,b="Happy 2027 from Koh Nomad","Vœux + départs 2027 (tableau d'aéroport)."
    if d==D(2027,1,4): q,b="Siem Reap is LIVE","Tableau d'aéroport : Siem Reap LIVE, Bangkok/KL/Samui DEPARTED, Phnom Penh ON TIME. CTA top 10 Siem Reap."
    if d==D(2027,1,12): q,b="Phnom Penh is LIVE","Tableau d'aéroport : Phnom Penh LIVE, Siem Reap DEPARTED. CTA top 10 Phnom Penh."
    q,b=q.format(v=v),b.format(v=v)
    add(d,"12:00",IG12,q,b); add(d,"09:00",["Pinterest"],f"Épingle : {q}","Couverture du carrousel du jour.")
    add(d,"10:00",STORY,f"Story : {q}","Sondage ou quiz sur le sujet du jour + sticker lien.")
    if d.weekday() in (0,2,4): add(d,"17:00",REEL,f"Réel : {q}","Carrousel du jour animé (ffmpeg), son tendance ajouté par Muse.")
    d+=dt.timedelta(days=1)
json.dump(P,open("plan-a-produire.json","w"),ensure_ascii=False,indent=1); print(len(P))
