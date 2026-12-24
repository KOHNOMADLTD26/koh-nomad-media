# Fêtes 2026 : 24/12 gift guide, 25/12 Christmas, 31/12 New Year around the world. Gabarit Pulse validé. Prix = catalogue public du 24/12.
D = dict(src="KOH NOMAD", srcpill="KOH NOMAD")
def P(slug, tag, date, cover, slides, kw, label, cta, url="koh-nomad.app", pill="Free", **kw2):
    d = dict(D, slug=slug, tag=tag, date=date, cover=cover, slides=slides, kw=kw, kw_label=label, cta=cta, url=url, pill=pill); d.update(kw2); return d

POSTS = [
 P("2026-12-24", "GIFT GUIDE", "24 DEC 2026", ("TREAT YOURSELF. *ZERO LUGGAGE.*", "Last-minute gifts for people who work from anywhere"),
  [("stat", "$0.99", "BOARDING PASS", "Day one in a new city, sorted.", "Bangkok, Kuala Lumpur, Koh Samui. Phone-sized PDF."),
   ("stat", "$3.99", "CITY GUIDE", "Where to work, the full list.", "Bangkok, KL, Koh Samui, Siem Reap, Phnom Penh."),
   ("stat", "$9.99", "THE 100 ESSENTIALS", "One e-book, 100 actions.", "Wealth, travel, freelancing, AI ideas and more."),
   ("stat", "$19", "PLANNER 2027", "Your year on paper.", "The Digital Nomad Planner 2027."),
   ("list", "AND *FREE.*", ["Your KOH NOMAD Passport.", "The Top 10 of every city.", "Pulse, every morning."])],
  "0 KG", "Weight", "Instant download, nothing to pack. Link in bio.", url="koh-nomad.app/the-100", pill="From $0.99"),
 P("2026-12-25", "MERRY CHRISTMAS", "25 DEC 2026", ("MERRY *CHRISTMAS.*", "From the KOH NOMAD crew, wherever you are"),
  [("text", "OUR GIFT: *IT'S FREE.*", "No trial, no card. The basics of KOH NOMAD stay free, today and every day."),
   ("list", "YOURS *FOR FREE.*", ["A Passport: all your links, one page.", "The Top 10 work spots of every city.", "Pulse: the news that matters."]),
   ("text", "WORKING *TODAY?*", "No judgement. Find a quiet café or a coworking near you on the map."),
   ("text", "OR *LOG OFF.*", "The best gift for a founder: one full day without notifications."),
   ("list", "FROM US *TO YOU.*", ["Thank you for joining the journey.", "Five cities live, more in 2027.", "See you on the road."])],
  "FREE", "It's", "Create your free Passport in 30 seconds. Link in bio.", url="koh-nomad.app/member/passport", pill="Free Passport"),
 P("2026-12-31", "NEW YEAR'S EVE", "31 DEC 2026", ("NEW YEAR *AROUND THE WORLD.*", "How the world says hello to 2027"),
  [("list", "AT *MIDNIGHT.*", ["Spain: 12 grapes, one per chime.", "Colombia: a walk with an empty suitcase.", "Denmark: jump off a chair."]),
   ("stat", "108", "BELLS IN JAPAN", "Temples ring them before midnight.", "A Buddhist purification ritual."),
   ("list", "FOR *LUCK.*", ["Philippines: 12 or 13 round fruits.", "Brazil: white clothes, seven waves.", "Greece: a pomegranate on the door."]),
   ("text", "SAMOA *COUNTS TWICE.*", "Samoa and American Samoa sit on different time zones: one night, two countdowns."),
   ("list", "OUR CITIES *GO AGAIN.*", ["Thailand: Songkran, mid-April.", "Cambodia: Khmer New Year, mid-April.", "Lunar New Year: 6 February 2027."])],
  "2027", "Hello", "Where will you count down? Tell us in the comments.", url="koh-nomad.app/pulse", pill="Pulse", src="National Geographic, AFAR", srcpill="Around the world"),
]
