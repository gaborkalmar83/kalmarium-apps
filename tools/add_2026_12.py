"""One-time: adds the apps that went live in December 2026, with their pictures. Run once: python -I tools/add_2026_12.py"""
import json
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; D = Path("C:/dev")
P = "The store shows the price in your country."
A = [
 dict(id="pipwhistle", name="Pipwhistle", descriptor="Mexican Train dominoes", category="games", package="com.kalmarium.pipwhistle", host="pipwhistle", accent="#D9641E", ad=True,
  hook="Mexican Train dominoes with a deal you can check, big tiles and your own house rules",
  bullets=["Double 6, 9 and 12 sets, for 2 to 4 players", "The shuffle is locked before you cut, so you can check it", "Plays offline, against the computer or passing the phone"],
  audience="Domino players who like large tiles", price="Free, with an ad between rounds; Premium removes ads, by month, year or once",
  long="Pipwhistle is Mexican Train dominoes for one phone. Play against computer players that see only their own tiles, or pass the phone round the table. Before every round the shuffle is locked and you see its code, then you cut, and after the round you can check that nothing changed. Tiles come in three sizes, with coloured dots or plain numbers, and there is a high contrast table. Set your own rules for doubles, drawing and the first turn. A score pad helps when you play with real dominoes. It works without internet and needs no account.",
  who="Families and solo players who know the game from the kitchen table, and anyone who needs big, clear tiles.", pick="Pipwhistle for Mexican Train dominoes with big tiles.",
  tile="Pipwhistle title with domino tiles", shots=[(1, "The locked shuffle with its code, before you cut the tiles"), (2, "A Mexican Train table with large domino tiles"), (5, "New game settings with double 6, 9 and 12 sets")]),
 dict(id="arbor", name="Arbor", descriptor="mind-map task manager", category="tools", package="com.kalmarium.arbor", host="arbor", apple="6851099327", accent="#2F7D5B",
  hook="Put tasks, notes and projects on a mind map, and see what is next in smart lists",
  bullets=["Drag a branch and everything on it moves along", "Today, Upcoming, Deadlines and more smart lists", "Board view, reminders, repeats and Markdown notes"],
  audience="People who plan visually", price="Free",
  long="Arbor is a task manager that looks like a tree. Tasks, notes and subprojects sit on a canvas, and you drag them where they belong. Smart lists such as Today, Upcoming and Deadlines show what is next, and any workspace can also be a board with To do, In progress and Done. Notes support checklists, tables and photos. On Android you can also see your phone's calendars and connect Google Tasks or Microsoft 365 if you want. On iPhone everything stays on the device, without sync. No account with us is needed.",
  who="Anyone whose projects do not fit in a flat list.", pick="Arbor to plan tasks and projects on a mind map.",
  tile="Arbor title with a mind map of tasks", shots=[(0, "The Arbor dashboard with today's tasks"), (1, "The Arbor menu with coloured smart lists"), (2, "An Arbor mind map with projects and tasks")]),
 dict(id="color-noiser", name="Color Noiser", descriptor="noise generator for sleep and focus", category="tools", package="com.kalmarium.colornoiser", host=None, apple="6851104469", accent="#B8873B", ad=True, ai=True,
  hook="White, pink, brown, green, blue and grey noise, made live on your phone and never looping",
  bullets=["Blend two noise colours with one slider", "Sleep timer from 15 minutes to 8 hours, with a slow fade", "Plays with the screen off and without internet"],
  audience="People who sleep or work better with steady sound", price="Free, one small banner; a one-time purchase removes it",
  long="Color Noiser makes six colours of noise on your phone: white, pink, brown, green, blue and grey. The sound is generated live, so there is no recording that repeats. All colours have the same loudness, so switching never jumps. Blend any two with one slider, set a sleep timer that fades out slowly, and let it play with the screen off. Five looks, from dark obsidian to marble, suit a bedside table. It is a sound aid, not a medical device.",
  who="Light sleepers, people in noisy offices and anyone who likes a steady sound in the background.", pick="Color Noiser for brown, pink or white noise with a sleep timer.",
  tile="Color Noiser title with a metal volume knob", shots=[(0, "Color Noiser playing brown noise in the Obsidian look"), (1, "A blend of green and brown noise in the Forest look"), (4, "Blue noise in the light Marble look")]),
 dict(id="sawtally", name="Sawtally", descriptor="plywood cut list planner", category="tools", package="com.kalmarium.sawtally", host="sawtally", apple="6851409510", accent="#C98A1B",
  hook="Turn a parts list into a plywood cutting plan, with every cut in order",
  bullets=["Inches with fractions to 1/32, feet or millimetres", "Counts blade width, grain and edge trim", "Shopping list, leftovers bin, PDF and CSV"],
  audience="Woodworkers and home builders", price="Free for one project with up to 10 parts; Pro per year or once",
  long="Sawtally plans how to cut plywood and boards. Type the parts, choose the wood, and it looks for a layout with little waste. Every cut runs from edge to edge, so a table saw, panel saw or track saw can make it. Blade width, grain direction and edge trim are part of the plan, and pieces you already have are used first. In the workshop you see one big number at a time and tick it off. A shopping list tells you how many sheets to buy. No account, no ads, and it works offline.",
  who="Hobby woodworkers, cabinet makers and people who build their own shelves.", pick="Sawtally to plan plywood cuts with little waste.",
  tile="Sawtally title with a sheet of plywood divided into parts", shots=[(1, "A finished cut plan for a bookcase"), (3, "One cut at a time in big numbers"), (5, "A shopping list with sheets, boards and prices")]),
 dict(id="snag-heron", name="Snag Heron", descriptor="new home snag list", category="tools", package="com.kalmarium.snagheron", host="snagheron", apple="6851409017", accent="#C2410C",
  hook="Walk through your new home, photograph every defect and hand the builder one numbered report",
  bullets=["About 250 checks, sorted by room and trade", "Photo, arrow and a few words in seconds", "PDF report, follow-up visits and warranty dates"],
  audience="Buyers of a new home", price="Free for one home with 10 items; Home pass once or Pro per year",
  long="Snag Heron helps you inspect a new home room by room. About 250 checks tell you what to look at and how to test it, and some change with your country: the United Kingdom, Ireland, the Netherlands or the United States. Take a photo of what is wrong, drag an arrow to it and add a few words. The app makes a numbered PDF report for the builder. Later you mark items as fixed, refused or open again, and the numbers never change. Homes, notes and photos stay on your phone.",
  who="People who get the keys to a new home, and anyone who walks through a renovation with a list.", pick="Snag Heron to list defects in a new home for the builder.",
  tile="Snag Heron title with a heron next to a new home", shots=[(1, "A numbered snag list for a new home"), (2, "A photo of a defect with an arrow"), (4, "The PDF report for the builder")]),
 dict(id="litter-ribbon", name="Litter Ribbon", descriptor="record book for dog breeders", category="tools", package="com.kalmarium.litterribbon", host="litterribbon", accent="#C8553D",
  hook="Weigh a whole litter with one thumb and see at once which puppy is not gaining",
  bullets=["The screen takes the colour of the puppy on the scale", "Heats, due dates, care dates and reminders", "Waiting list and notes for new families"],
  audience="Small home dog breeders", price="Free for one dog and one litter; Pro per month or year",
  long="Litter Ribbon is a record book for people who breed dogs at home. Every puppy has a ribbon colour, and the screen turns that colour while you type its weight. The ribbons on the rack grow with the puppies, so you see the whole litter at a glance. When a puppy loses weight or stops gaining, the app says so and tells you to call your vet. It also keeps heats, matings, due dates, the birth log, care dates and the waiting list. Records stay on your phone. It does not replace a vet.",
  who="Breeders with one or a few dogs who now use a notebook and a kitchen scale.", pick="Litter Ribbon to keep puppy weights and litter records.",
  tile="Litter Ribbon title with coloured puppy ribbons", shots=[("1-weigh", "Weighing a puppy with large number keys"), ("2-rack", "A rack of ribbons that shows how each puppy grows"), ("4-due", "The due date window for a litter")]),
 dict(id="saylergy", name="Saylergy", descriptor="food allergy travel cards", category="tools", package="com.kalmarium.saylergy", host="saylergy", accent="#C62828", paid="9.99",
  hook="Show the kitchen what you cannot eat, in 22 languages for 30 countries in Europe",
  bullets=["The 14 EU allergen groups plus single nuts and cereals", "Questions the kitchen answers with one tap", "Emergency card, printable PDF, works offline"],
  audience="Travellers with a food allergy, coeliac disease or intolerance", price="Paid once, no ads and no subscription",
  long="Saylergy makes a clear card for food allergy, coeliac disease or food intolerance in the language of the country you are in. Each line is repeated in your own language, so you always know what it says. Tick your foods once and the card is ready for 30 countries in Europe. The kitchen can answer questions with one tap, and there is an emergency card with the number 112. The sentences are fixed and were translated and checked with software tools, not by human translators. The app cannot make food safe and gives no medical advice.",
  who="People who eat out abroad with an allergy, and parents of a child with one.", pick="Saylergy to explain a food allergy in restaurants abroad.",
  tile="Saylergy title with an allergy card", shots=[(1, "A food allergy card in Italian with English below"), (2, "A question the kitchen answers with one tap"), (5, "The emergency card in Spanish")]),
 dict(id="kinlantern", name="Kinlantern", descriptor="family emergency binder", category="tools", package="com.kalmarium.kinlantern", host="kinlantern", accent="#D08A1E",
  hook="Write down who to call, where things are and what the dog eats, for the day somebody needs it",
  bullets=["Short questions, ten sections, a few calm evenings", "Lists for the first 24 hours and the first month", "Print it, or lock it in an encrypted file"],
  audience="Families who want their affairs in order", price="Free for two sections; all ten per year or once",
  long="Kinlantern asks short questions and turns your answers into a family binder. People to call, bills that must go on, home, pets, children, wishes and where papers are each have a section. From your answers it makes two lists: the first 24 hours and the first month. Print it on A4 or US Letter, or put it in a locked file for a person you trust. Everything is stored encrypted on your phone, behind a PIN, with no account and no cloud. It never asks for passwords. It is not a will and not legal advice.",
  who="Parents, people who live alone and anyone who looks after somebody else's papers.", pick="Kinlantern to make a family emergency binder.",
  tile="Kinlantern title with a lit lantern", shots=[(1, "The family binder with its progress and dates"), (2, "The list for the first 24 hours"), (4, "Print and share options for the binder")]),
 dict(id="tagfold", name="Tagfold", descriptor="livestock record book", category="tools", package="com.kalmarium.tagfold", host="tagfold", accent="#B98900",
  hook="Type the last digits of an ear tag and see the animal, its family and its treatments",
  bullets=["Sheep, goats, cattle, pigs, poultry, rabbits and more", "Shows when milk, meat and eggs are OK again", "Births, weights, eggs, costs and sales in one book"],
  audience="Small farms and smallholders", price="Free for up to 10 animals, a flock counts as one; Pro per year",
  long="Tagfold is an offline record book for a small farm. Type the last digits of the ear tag and you see the animal, its family and its treatments. Enter the waiting days from the label, and the book shows when milk, meat and eggs are OK again. Treat, weigh, move or sell a whole group in one go. Lambing, kidding, calving and hatching fill in the parents for you. Eggs, milk and money add up to a year in numbers. No account and no server. It is a private book, not an official animal register.",
  who="People with a few sheep, goats, cows or hens who now use paper or a spreadsheet.", pick="Tagfold to keep records of farm animals.",
  tile="Tagfold title with yellow ear tags", shots=[(1, "Finding an animal by its ear tag number"), (2, "A goat's page that shows when milk is OK again"), (5, "The year in numbers with milk, eggs and costs")]),
]
IMG = {"arbor": ("store/play/feature-1024x500.png", "store/play/icon-512.png", ["s1", "s2", "s3"], "store/play/shots/%s.png"),
 "color-noiser": ("store/play/feature-1024x500.png", "store/play/icon-512.png", ["01", "02", "03", "04", "05"], "store/play/phone-%s.png"),
 "pipwhistle": ("store/play/feature-1024x500.png", "store/icon-512.png", None, "store/play/phone/%s.png"),
 "litter-ribbon": ("store/art/play-feature-1024x500.png", "store/art/play-icon-512.png", None, "store/art/play-phone/%s.png"),
 "tagfold": ("store/pictures/play-feature-1024x500.png", "art/play-icon-512.png", None, "store/pictures/play-phone/%s.png")}
def tile(f):
    """800x450 from the 1024x500 feature picture: a small crop at the sides, and the edge rows repeated at top and bottom."""
    z = Image.open(f).convert("RGB").resize((860, 420), Image.LANCZOS).crop((8, 0, 808, 420)); o = Image.new("RGB", (800, 450)); o.paste(z, (0, 15))
    o.paste(z.crop((0, 0, 800, 1)).resize((800, 15)), (0, 0)); o.paste(z.crop((0, 419, 800, 420)).resize((800, 15)), (0, 435)); return o
f = R / "data/apps.json"; d = json.loads(f.read_text("utf-8")); have = {a["id"] for a in d["apps"]}
for a in A:
    s = a["id"]; o = R / "img" / s; o.mkdir(exist_ok=True)
    feat, icon, names, pat = IMG.get(s, ("store/pictures/play-feature-1024x500.png", "store/pictures/play-icon-512.png", None, "store/pictures/play-phone/%s.png"))
    tile(D / s / feat).save(o / "tile.webp", quality=82); Image.open(D / s / icon).convert("RGB").resize((192, 192), Image.LANCZOS).save(o / "icon.webp", quality=88)
    for n, (k, _) in enumerate(a["shots"], 1):
        i = Image.open(D / s / (pat % (names[k] if names else k))).convert("RGB"); i.resize((360, round(i.height * 360 / i.width)), Image.LANCZOS).save(o / f"shot-{n}.webp", quality=72)
    q = R / "img/press" / s; q.mkdir(parents=True, exist_ok=True); ic = Image.open(D / s / icon).convert("RGB").resize((512, 512), Image.LANCZOS)
    ic.quantize(192, dither=Image.Dither.NONE).save(q / "icon-512.png", optimize=True)
    for n, (k, _) in enumerate(a["shots"], 1):
        i = Image.open(D / s / (pat % (names[k] if names else k))).convert("RGB"); i.resize((720, round(i.height * 720 / i.width)), Image.LANCZOS).save(q / f"screenshot-{n}.jpg", quality=80, optimize=True)
    if s in have: continue
    e = dict(id=s, name=a["name"], descriptor=a["descriptor"], category=a["category"], package=a["package"])
    if a.get("apple"): e["appStore"] = {"id": a["apple"], "url": "https://apps.apple.com/app/id" + a["apple"]}
    e.update(site="https://%s.kalmarium.com/" % (a["host"] or (D / (s + "-info") / "CNAME").read_text().strip().split(".")[0]), hook=a["hook"], bullets=a["bullets"], audience=a["audience"], price=a["price"],
      offerPrice=a.get("paid", "0"), offerCurrency="USD" if a.get("paid") else "EUR", schemaType="VideoGame" if a["category"] == "games" else "MobileApplication",
      applicationCategory={"games": "GameApplication"}.get(a["category"], {"saylergy": "TravelApplication", "color-noiser": "LifestyleApplication", "kinlantern": "LifestyleApplication", "arbor": "BusinessApplication"}.get(s, "UtilitiesApplication")),
      accent=a["accent"], long=a["long"], who=a["who"], pick=a["pick"], alt={"icon": a["name"] + " app icon", "tile": a["tile"], "shots": [t for _, t in a["shots"]]}, aiArt=s in ("color-noiser", "sawtally", "snag-heron", "kinlantern"), video=None, youtube="")
    order = [x["category"] for x in d["apps"]]; pos = len(order) - order[::-1].index(a["category"]); d["apps"].insert(pos, e)
next(a for a in d["apps"] if a["id"] == "bilingua").setdefault("appStore", {"id": "6840310734", "url": "https://apps.apple.com/app/id6840310734"})
f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"); print(len(d["apps"]))
