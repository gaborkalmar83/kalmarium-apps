"""One-time: adds Pylonfall, Grudge Row, Low Room (Google Play) and Batter Canal (App Store first). Run once: python -I tools/add_2027_01_01.py"""
import json
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; D = Path("C:/dev")
PK = "store/pictures/play-phone/%d.png"
A = [
 dict(id="pylonfall", name="Pylonfall", descriptor="3D sci-fi tower defense", category="games", package="com.kalmarium.pylonfall", host="pylonfall", accent="#0E7490", cat="GameApplication", x=0, ai=True,
  feat="store/play/feature-1024x500.png", icon="store/play/icon-512.png",
  hook="A 3D sci-fi tower defense against enemies by land, air and sea",
  bullets=["Ten tower types, each with its own special upgrade", "A campaign of 99 missions with boss machines", "Plays offline, no account needed"],
  audience="Tower defense players", price="Free with a small banner on the menus; one payment removes it",
  long="Pylonfall is a 3D sci-fi tower defense. You build pylons on a dark, glowing battlefield and hold the core against walkers, gunships, warships and machines that dig. Every wave shows what is coming, so you can plan ahead. There are ten towers, from the Pulse Laser to the Torpedo Bay, each with three upgrade levels and a special upgrade of its own. The campaign has 99 missions with named bosses such as the Titan and the Leviathan, and Skirmish mode builds fresh maps in three sizes. The banner never shows during a mission.",
  who="People who like to plan a defense, then watch it hold.", pick="Pylonfall for tower defense with towers you place yourself.",
  tile="A glowing blue battlefield seen from above, with the title Pylonfall", shots=[("store/play/phone-01.png", "A river map in Pylonfall with the Titan boss on its way"), ("store/play/phone-02.png", "Choosing a tower to build"), ("store/play/phone-03.png", "A red desert map just before wave nine")]),
 dict(id="grudge-row", name="Grudge Row", descriptor="Spite and Malice card game", category="games", package="com.kalmarium.grudgerow", host="grudgerow", accent="#7A1F33", cat="GameApplication", x=122, ai=True,
  hook="Spite and Malice against six painted rogues, with very large cards",
  bullets=["Your own house rules for piles, stacks, jokers and aces", "Six rogues who each play differently", "Two people can share one phone"],
  audience="Card players who know Spite and Malice, also called Cat and Mouse", price="Paid once, no ads and nothing more to buy", paid="4.99",
  long="Grudge Row is the card game Spite and Malice, the way it is played at the kitchen table. Six rogues hang on the wall. Pick one, sit down, and be the first to empty your goal pile. Silas hoards his kings, Finn forgets what he was saving, and Colonel Marsh thinks ahead. You set the goal pile, the stacks in the middle, the jokers and the aces the way you do it at home. The numbers fill the card, so you can read them at arm's length. Every shuffle is fixed before the deal, and you can check it afterwards.",
  who="People who play cards at home and want large, clear cards.", pick="Grudge Row for Spite and Malice.",
  tile="Three painted card players holding their cards next to the title Grudge Row", shots=[(PK % 1, "A game against Silas Crowe in Grudge Row"), (PK % 2, "Six rogues on the wall to choose from"), (PK % 3, "Large cards with numbers that fill the card")]),
 dict(id="batter-canal", name="Batter Canal", descriptor="cozy Dutch pancake game", category="games", package="com.kalmarium.battercanal", host="battercanal", accent="#2C5AA0", cat="GameApplication", x=61, ai=True, apple="6852070216", iosOnly=True,
  hook="Pour, brown and flip Dutch pancakes in one black iron pan",
  bullets=["24 days of story with ten regular guests", "No countdowns, and orders are drawn in chalk", "No ads, no account, works without the internet"],
  audience="Players who like calm cooking games", price="Paid once, no ads and nothing more to buy", paid="2.99",
  long="Batter Canal is a calm cooking game in a warm kitchen on a canal in Utrecht. Hold your finger over the pan and batter runs from the jug. Move, and you draw the shape. The batter spreads, bubbles and browns, and then you flick up to turn it over. The story runs for 24 days in snowy Utrecht and a misty windmill village, with ten guests who come back and remember your last pancake. You lay 21 toppings by hand and bake poffertjes in a pan with 14 hollows. There are no countdowns and no angry faces.",
  who="People who want a slow, friendly game for a few minutes a day.", pick="Batter Canal to bake pancakes without a clock.",
  tile="A grey cat next to a pancake with a heart in a black iron pan, in front of Delft blue tiles", shots=[(PK % 1, "A pancake browning in the pan in Batter Canal"), (PK % 2, "A pancake in the air above the pan"), (PK % 3, "Lotte, a guest at the window table")]),
 dict(id="low-room", name="Low Room", descriptor="bass guitar coach", category="learning", package="com.kalmarium.lowroom", host="lowroom", accent="#9A4A12", cat="MusicApplication", x=0, ai=True,
  hook="Play bass with a band and see on every note if you are early or late",
  bullets=["44 bass lines in eight styles and 30 short lessons", "A tuner for four and five strings", "The sound is used at once, never saved and never sent"],
  audience="People who learn bass guitar at home", price="Tuner, lessons 1 to 5 and one full line are free; a monthly or yearly subscription opens the rest",
  long="Low Room listens while you play bass and tells you, note by note and in milliseconds, if you were early or late. A band of drums and keys counts in and plays, and a needle like the one on an old amp leans left or right. After each take you get one plain answer and one thing to try next. There are 44 lines in eight styles, from rock to walking bass, and 30 lessons that start with one string and one sound. You can slow the band down or loop two bars. It has no ads and needs no account.",
  who="People who own a bass and practise alone at home.", pick="Low Room to play bass in time.",
  tile="A glowing tube amplifier and bass strings next to the title Low Room", shots=[(PK % 1, "Playing along with a band in Low Room, 8 milliseconds late"), (PK % 2, "The result after a take with one clear answer"), (PK % 3, "The tuner with its warm needle")]),
]
def tile(f, x):
    """800x450 from the 1024x500 feature picture: a crop at the sides, x chosen so that the title stays whole."""
    return Image.open(f).convert("RGB").resize((922, 450), Image.LANCZOS).crop((x, 0, x + 800, 450))
f = R / "data/apps.json"; d = json.loads(f.read_text("utf-8")); have = {a["id"] for a in d["apps"]}
for a in A:
    s = a["id"]; src = D / s; o = R / "img" / s; o.mkdir(exist_ok=True); q = R / "img/press" / s; q.mkdir(parents=True, exist_ok=True)
    feat, icon = src / a.get("feat", "store/pictures/play-feature-1024x500.png"), src / a.get("icon", "store/pictures/play-icon-512.png")
    tile(feat, a["x"]).save(o / "tile.webp", quality=82); ic = Image.open(icon).convert("RGB"); ic.resize((192, 192), Image.LANCZOS).save(o / "icon.webp", quality=88)
    ic.resize((512, 512), Image.LANCZOS).quantize(192, dither=Image.Dither.NONE).save(q / "icon-512.png", optimize=True)
    for n, (k, _) in enumerate(a["shots"], 1):
        i = Image.open(src / k).convert("RGB")
        i.resize((360, round(i.height * 360 / i.width)), Image.LANCZOS).save(o / f"shot-{n}.webp", quality=54); i.resize((720, round(i.height * 720 / i.width)), Image.LANCZOS).save(q / f"screenshot-{n}.jpg", quality=80, optimize=True)
    if s in have: continue
    e = dict(id=s, name=a["name"], descriptor=a["descriptor"], category=a["category"], package=a["package"])
    if a.get("apple"): e["appStore"] = {"id": a["apple"], "url": "https://apps.apple.com/app/id" + a["apple"]}
    if a.get("iosOnly"): e["iosOnly"] = True  # no Google Play page yet: remove this line in apps.json when it is live
    e.update(site="https://%s.kalmarium.com/" % a["host"], hook=a["hook"], bullets=a["bullets"], audience=a["audience"], price=a["price"], offerPrice=a.get("paid", "0"), offerCurrency="USD" if a.get("paid") else "EUR",
      schemaType="VideoGame" if a["category"] == "games" else "MobileApplication", applicationCategory=a["cat"], accent=a["accent"], long=a["long"], who=a["who"], pick=a["pick"],
      alt={"icon": a["name"] + " app icon", "tile": a["tile"], "shots": [t for _, t in a["shots"]]}, aiArt=a["ai"], video=None, youtube="")
    order = [x["category"] for x in d["apps"]]; d["apps"].insert(len(order) - order[::-1].index(a["category"]), e)
g, l = (next(c for c in d["categories"] if c["id"] == x) for x in ("games", "learning"))
def rep(o, k, *rs):
    for a, b in rs:
        if b in o[k]: continue
        assert o[k].count(a) == 1, (k, a); o[k] = o[k].replace(a, b)
F = lambda c, q: next(x for x in c["faq"] if x["q"] == q)
g["description"] = "Games from Kalmarium: trivia, mahjong, dominoes, canasta, Spite and Malice, tower defense, a tank shooter, a maze chase, cross-stitch and Dutch pancakes."
rep(g, "h1", ("canasta, tank shooter, tower defense, maze chase and cross-stitch", "card games, tank shooter, tower defense, maze chase, cross-stitch and pancakes"))
rep(g, "intro", ("Eight games", "Eleven games"), ("a 3D maze chase and a cozy cross-stitch puzzle.", "a 3D maze chase, a cozy cross-stitch puzzle, a 3D sci-fi tower defense, Spite and Malice against six painted rogues, and a calm kitchen where you bake Dutch pancakes."),
    ("Sunday Canasta and Tankageddon can be played", "Sunday Canasta, Tankageddon, Pylonfall, Grudge Row and Batter Canal can be played"))
rep(F(g, "Which of these games work offline?"), "a", ("Pipwhistle and Sunday Canasta play offline", "Pipwhistle, Sunday Canasta, Pylonfall, Grudge Row and Batter Canal play offline"))
rep(F(g, "Are they free?"), "a", ("Seven of the eight are free to start. Sunday Canasta is paid once and has no ads.", "Eight of the eleven are free to start. Sunday Canasta, Grudge Row and Batter Canal are paid once and have no ads."),
    ("Gleamhold shows a banner on menus and end screens only,", "Gleamhold shows a banner on menus and end screens only, Pylonfall shows one on its menus and never during a mission,"), ("Gleamhold and CyberManiac also offer", "Gleamhold, CyberManiac and Pylonfall also offer"))
rep(F(g, "Do I need an account?"), "a", ("CyberManiac and Stitch Parade need no account", "CyberManiac, Stitch Parade, Pylonfall, Grudge Row and Batter Canal need no account"))
rep(F(g, "Which one should I start with?"), "a", ("with upgrades and Stitch Parade for a cozy puzzle.", "with upgrades, Stitch Parade for a cozy puzzle, Pylonfall for tower defense where you place every tower, Grudge Row for Spite and Malice, and Batter Canal for a calm cooking game on iPhone and iPad."))
rep(l, "title", ("Languages, Grammar and Exam Practice", "Languages, Exams and Bass Guitar"))
rep(l, "description", ("study grammar with Bilingua Tutor and practise for exams with Prep 4 Cert and Tailcomb.", "study grammar with Bilingua Tutor, practise for exams, and play bass in time with Low Room."))
rep(l, "h1", ("languages, grammar and exam practice", "languages, grammar, exam practice and bass guitar"))
rep(l, "intro", ("Six apps", "Seven apps"), ("with original practice questions.", "with original practice questions. Low Room listens while you play bass and shows if you are in time."))
rep(F(l, "Do these apps need an account or a subscription?"), "a", ("Tailcomb and Zegwoord have a free part", "Tailcomb, Zegwoord and Low Room have a free part"))
f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"); print(len(d["apps"]))
