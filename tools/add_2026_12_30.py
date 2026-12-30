"""One-time: adds the eight apps that went live between 27 and 30 December 2026. Run once: python -I tools/add_2026_12_30.py"""
import json
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; D = Path("C:/dev")
A = [
 dict(id="sunday-canasta", name="Sunday Canasta", descriptor="hand and foot canasta", category="games", package="com.kalmarium.sundaycanasta", host="sundaycanasta", apple="6851746545", accent="#C7402D", paid="4.99", cat="GameApplication", ai=False,
  hook="Hand and foot canasta against the computer, with your own house rules and big cards",
  bullets=["Three ready rule sets, plus house rules you change yourself", "Every no comes with a reason", "No ads, plays offline"],
  audience="Canasta players who like large cards", price="Paid once, no ads and no subscription",
  long="Sunday Canasta is the hand and foot card game for one person. You play with a computer partner, Rose, against two others. Choose easy, medium or hard, start from a ready rule set and change them to the way your own table plays. Cards are large, and if a move is not allowed the game tells you why. After every round you see the full score sheet. There are no ads, no account and nothing more to buy.",
  who="People who know hand and foot from the kitchen table and want a round when nobody is around.", pick="Sunday Canasta for hand and foot with your own house rules.",
  tile="Sunday Canasta title with playing cards", icon="store/graphics/play-icon-512.png", feat="store/graphics/play-feature-1024x500.png", shots=[("store/graphics/android-phone/1-table.png", "The Sunday Canasta table with large cards"), ("store/graphics/android-phone/2-rules.png", "House rules for a new game"), ("store/graphics/android-phone/5-score.png", "The score sheet after a round")]),
 dict(id="tailcomb", name="Tailcomb", descriptor="cosmetology exam coach", category="learning", package="com.kalmarium.tailcomb", host="tailcomb", apple="6851776549", accent="#C8372D", cat="EducationalApplication",
  hook="Practice the hands-on part of the US cosmetology exam with a calm voice and a clock, plus 512 theory questions",
  bullets=["Ten practical parts, step by step, hands-free if you like", "A full dry run with the real times", "Every theory answer tells you why"],
  audience="US cosmetology students", price="Free part with sample questions and one hands-on part; a paid plan opens the rest",
  long="Tailcomb helps you get ready for the cosmetology state board exam in the United States. Prop up your phone and a voice tells you the next step while a ring shows how long it should take. The ten parts follow the national practical exam, from set up and haircutting to blood exposure. The theory shelf has 512 questions in twelve subjects, each with the reason behind the answer. Your state sets its own rules and pass mark, so check those too. It is a study aid, not an official exam product.",
  who="Students who can do the work but want to practise it with a clock running.", pick="Tailcomb to practise for the cosmetology state board exam.",
  tile="Tailcomb title with nail polish bottles", shots=[(1, "A hands-on step with a timer ring"), (2, "The theory shelf with a bottle for each subject"), (5, "A theory question with the reason for the answer")]),
 dict(id="zegwoord", name="Zegwoord", descriptor="Dutch word practice with pictures", category="learning", package="com.kalmarium.zegwoord", host="zegwoord", apple="6851853295", accent="#1F5673", cat="EducationalApplication",
  hook="A calm Dutch book of words and pictures, shaped like a house, with your own photos and voice",
  bullets=["Entirely in Dutch, one word at a time", "Hear the word slowly, or only its first sound", "A board with everyday sentences the phone says aloud"],
  audience="Dutch speakers who search for words, and their families", price="Free for the kitchen, the living room and ten words of your own; the rest per month, per year or once",
  long="Zegwoord is an app in Dutch for practising words together or alone. You see a Dutch house, cut open like a doll's house. Tap the kitchen and the light goes on: there are the cup, the spoon and the bread. Tap one and it fills the screen while you hear the word slowly. Add your own words with a photo and your own voice, such as the name of a grandchild. There is no clock, no score and no right or wrong. It is a practice book, not a treatment.",
  who="Families and helpers of someone who knows what they mean but cannot find the word.", pick="Zegwoord to practise Dutch words with pictures and your own voice.",
  tile="Zegwoord title with a Dutch house", shots=[(1, "The house with all its rooms in Zegwoord"), (2, "The kitchen with cup, spoon and bread"), (3, "One word with its picture and sound")]),
 dict(id="cumulocalus", slug="lodgekeep", name="Cumulocalus", descriptor="private AI chat", category="tools", package="com.kalmarium.cumulocalus", host="cumulocalus", accent="#C98A2E", cat="ProductivityApplication", ai=True,
  hook="Chat with AI models on your own network or with your own key, and see every address the app talks to",
  bullets=["Works with Ollama, LM Studio, llama.cpp and your own cloud key", "Chats are encrypted on your phone", "No account and no server of ours"],
  audience="People who run their own AI models", price="Free, one small banner outside the chats; a one-time purchase removes it",
  long="Cumulocalus is an AI chat app where you choose where the answers come from: a model on your home network, your own Anthropic or Azure OpenAI key, or a small model that runs on the phone. A line under the message box says where your words will go before you send them, and the Activity page lists every address the app's own code reached. Chats, settings and logs are encrypted on the phone. The app does not include a model: you connect one or download a small one from inside the app.",
  who="Anyone with a model server at home, and people who want to see where their chats go.", pick="Cumulocalus to chat with your own AI models.",
  tile="Cumulocalus title with a small tower", icon="store/play/icon-512.png", feat="store/play/feature-1024x500.png", shots=[("store/play/phone-01-chat.png", "A chat with a local model in Cumulocalus"), ("store/play/phone-02-activity.png", "The Activity page with every address the app reached"), ("store/play/phone-05-tasks.png", "Questions the app asks for you on a schedule")]),
 dict(id="talkquilt", name="Talkquilt", descriptor="talking board with pictures (AAC)", category="tools", package="com.kalmarium.talkquilt", host="talkquilt", apple="6851745907", accent="#21455C", paid="24.99", cat="EducationalApplication", ai=False,
  hook="Tap pictures and the device says it out loud, for people who cannot speak or not always",
  bullets=["More than 400 words ready on the first day", "Change every word, picture and colour, or record a voice", "Works offline, words never move out of place"],
  audience="People who talk with pictures, and those around them", price="Paid once, no ads and no subscription",
  long="Talkquilt is a talking board for children and adults who talk with pictures. Tap pictures, build a sentence and the device says it out loud. More than 400 words are ready to use, and Yes, No, Help, Pain and Stop are always on screen. Show 4 patches for a first try or up to 80 on a tablet. Every word, picture and colour can be changed, with your own photos and a recorded voice if you like. Hidden words keep their place, so the others never move. Any board can be printed as a PDF.",
  who="Families, teachers and speech therapists who set up a board for someone.", pick="Talkquilt for a talking picture board that you pay for once.",
  tile="Talkquilt title with coloured patches", icon="store/art/play-icon-512.png", feat="store/pictures/feature-1024x500.png", shots=[("store/pictures/play/1.jpg", "The Talkquilt home board with a sentence at the top"), ("store/pictures/play/3.jpg", "Changing a word, its picture and its colour"), ("store/pictures/play/6.jpg", "Choosing how many patches the board shows")]),
 dict(id="tub-otter", name="Tub Otter", descriptor="hot tub water care", category="tools", package="com.kalmarium.tubotter", host="tubotter", accent="#0E6B6B", cat="LifestyleApplication",
  hook="Tap in your test strip, see one next step and dose from the label of your own product",
  bullets=["One product at a time, in a fixed order", "Says clearly when to stay out of the water", "Water log, chart and care dates"],
  audience="Hot tub owners", price="Free log, chart and care dates with 3 dose results to try; subscription for more",
  long="Tub Otter helps you keep hot tub water clear, one step at a time. Dip a test strip, tap the pads that match, and see if the numbers are fine or if you should stay out. Then you get one next step, not a list of ten. Doses come from what is printed on your own pack, and the label of your product always wins. If a number is too high it tells you to wait or replace water, never to add more. The log, the chart and the care dates stay free.",
  who="People with a hot tub at home or in a rental, who are tired of guessing.", pick="Tub Otter to keep hot tub water in range.",
  tile="Tub Otter title with an otter in a hot tub", shots=[(1, "Tub Otter says when not to get in"), (2, "Entering a strip test by colour"), (4, "The water log as a chart")]),
 dict(id="choir-stall", name="Choir Stall", descriptor="choir part practice", category="tools", package="com.kalmarium.choirstall", host="choirstall", apple="6851844501", accent="#9E2B25", cat="MultimediaApplication",
  hook="Your own line stands large and red on one long sheet, and the choir sings along",
  bullets=["Opens MusicXML and MIDI files from your choir leader", "Slow down, loop hard bars, set how loud each voice is", "25 pieces in four parts ready to sing"],
  audience="Choir singers", price="Free with 25 pieces and one of your own; more per year or once",
  long="Choir Stall pulls your part out of the page. Your line stands large and red on one long folded sheet, the other voices stay pale around it, and the choir sings along. Play your part loud, hear only the others, slow the music down without changing the pitch, or go round a few hard bars. Record yourself and listen back with the choir. It opens MusicXML and MIDI files. It does not read photos or PDF pages, but you can write your own line by hand.",
  who="Sopranos, altos, tenors and basses who want to know their line before rehearsal.", pick="Choir Stall to learn your choir part.",
  tile="Choir Stall title with sheet music", shots=[(1, "The alto line large and red in Choir Stall"), (2, "Candles that set how loud each voice sings"), (3, "Looping the hard bars of a song")]),
 dict(id="crewslip", name="CrewSlip", descriptor="toolbox talks with sign-off", category="tools", package="com.kalmarium.crewslip", host="crewslip", apple="6851849377", accent="#2B4C8C", cat="BusinessApplication",
  hook="Short safety talks in five languages, signed by the crew on your phone, with a PDF as proof",
  bullets=["60 talks in English, Spanish, Polish, Portuguese and Ukrainian", "Everybody signs with a finger", "Works without internet, no account"],
  audience="Small building, roofing, landscaping and cleaning crews", price="Free for 5 full talks and 3 PDFs; all talks per month or year",
  long="CrewSlip is a pad of safety talks for crews that speak more than one language. Read the talk in English, show the same talk in another language in large letters, then pass the phone round for signatures. The ticket is kept with the date, the place and the names, and you can share it as a PDF. Under each talk you see which official page the facts come from. The translations were made with AI, and the English text counts. The app does not replace the safety training the law asks for.",
  who="Crew leaders who hold a weekly talk and need to show that they did.", pick="CrewSlip to hold and sign off toolbox talks.",
  tile="CrewSlip title with a safety talk ticket", shots=[(1, "Today's safety talk on the pad"), (2, "The same talk in Spanish"), (6, "A signed ticket ready to share as a PDF")]),
]

AI = {"tailcomb", "zegwoord", "cumulocalus", "tub-otter", "crewslip"}
def tile(f):
    """800x450 from the 1024x500 feature picture: a small crop at the sides, and the edge rows repeated at top and bottom."""
    z = Image.open(f).convert("RGB").resize((860, 420), Image.LANCZOS).crop((8, 0, 808, 420)); o = Image.new("RGB", (800, 450)); o.paste(z, (0, 15))
    o.paste(z.crop((0, 0, 800, 1)).resize((800, 15)), (0, 0)); o.paste(z.crop((0, 419, 800, 420)).resize((800, 15)), (0, 435)); return o
f = R / "data/apps.json"; d = json.loads(f.read_text("utf-8")); have = {a["id"] for a in d["apps"]}
for a in A:
    s = a["id"]; src = D / a.get("slug", s); o = R / "img" / s; o.mkdir(exist_ok=True); q = R / "img/press" / s; q.mkdir(parents=True, exist_ok=True)
    feat, icon = src / a.get("feat", "store/pictures/play-feature-1024x500.png"), src / a.get("icon", "store/pictures/play-icon-512.png")
    tile(feat).save(o / "tile.webp", quality=82); ic = Image.open(icon).convert("RGB"); ic.resize((192, 192), Image.LANCZOS).save(o / "icon.webp", quality=88)
    ic.resize((512, 512), Image.LANCZOS).quantize(192, dither=Image.Dither.NONE).save(q / "icon-512.png", optimize=True)
    for n, (k, _) in enumerate(a["shots"], 1):
        i = Image.open(src / (k if isinstance(k, str) else f"store/pictures/play-phone/{k}.png")).convert("RGB")
        i.resize((360, round(i.height * 360 / i.width)), Image.LANCZOS).save(o / f"shot-{n}.webp", quality=72); i.resize((720, round(i.height * 720 / i.width)), Image.LANCZOS).save(q / f"screenshot-{n}.jpg", quality=80, optimize=True)
    if s in have: continue
    e = dict(id=s, name=a["name"], descriptor=a["descriptor"], category=a["category"], package=a["package"])
    if a.get("apple"): e["appStore"] = {"id": a["apple"], "url": "https://apps.apple.com/app/id" + a["apple"]}
    e.update(site="https://%s.kalmarium.com/" % a["host"], hook=a["hook"], bullets=a["bullets"], audience=a["audience"], price=a["price"], offerPrice=a.get("paid", "0"), offerCurrency="USD" if a.get("paid") else "EUR",
      schemaType="VideoGame" if a["category"] == "games" else "MobileApplication", applicationCategory=a["cat"], accent=a["accent"], long=a["long"], who=a["who"], pick=a["pick"],
      alt={"icon": a["name"] + " app icon", "tile": a["tile"], "shots": [t for _, t in a["shots"]]}, aiArt=s in AI, video=None, youtube="")
    order = [x["category"] for x in d["apps"]]; d["apps"].insert(len(order) - order[::-1].index(a["category"]), e)
for s, n in {"pipwhistle": "6851776265", "litter-ribbon": "6851746613", "tagfold": "6851746001"}.items():
    a = next(x for x in d["apps"] if x["id"] == s)
    if "appStore" not in a:
        r = {}
        for k, v in a.items():
            r[k] = v
            if k == "package": r["appStore"] = {"id": n, "url": "https://apps.apple.com/app/id" + n}
        a.clear(); a.update(r)
g, l, t = (next(c for c in d["categories"] if c["id"] == x) for x in ("games", "learning", "tools"))
def rep(o, k, *rs):
    for a, b in rs:
        if b in o[k]: continue
        assert o[k].count(a) == 1, (k, a); o[k] = o[k].replace(a, b)
rep(g, "description", ("Pipwhistle dominoes, Tankageddon, Gleamhold tower defense, CyberManiac and Stitch Parade.", "Pipwhistle dominoes, Sunday Canasta, Tankageddon, Gleamhold, CyberManiac and Stitch Parade."))
rep(g, "h1", ("dominoes, tank shooter", "dominoes, canasta, tank shooter"))
rep(g, "intro", ("Seven games", "Eight games"), ("with a deal you can check, an arcade", "with a deal you can check, hand and foot canasta with your own house rules, an arcade"), ("Pipwhistle and Tankageddon can be played", "Pipwhistle, Sunday Canasta and Tankageddon can be played"))
F = lambda c, q: next(x for x in c["faq"] if x["q"] == q)
rep(F(g, "Which of these games work offline?"), "a", ("Mahjong365 and Pipwhistle play offline", "Mahjong365, Pipwhistle and Sunday Canasta play offline"))
rep(F(g, "Are they free?"), "a", ("Yes, all seven are free to start.", "Seven of the eight are free to start. Sunday Canasta is paid once and has no ads."), ("A purchase removes the ads in each.", "A purchase removes the ads in each of those."))
rep(F(g, "Do I need an account?"), "a", ("Pipwhistle, Tankageddon", "Pipwhistle, Sunday Canasta, Tankageddon"))
rep(F(g, "Which one should I start with?"), "a", ("Pipwhistle for Mexican Train dominoes, ", "Pipwhistle for Mexican Train dominoes, Sunday Canasta for hand and foot, "))
rep(l, "title", ("Learning Apps for Android: Languages, Grammar, Microsoft Exams", "Learning Apps: Languages, Grammar and Exam Practice"))
rep(l, "description", ("practise for 47 Microsoft exams with Prep 4 Cert.", "practise for exams with Prep 4 Cert and Tailcomb."))
rep(l, "h1", ("Learning apps for Android: languages, grammar and Microsoft exams", "Learning apps: languages, grammar and exam practice"))
rep(l, "intro", ("Four apps", "Six apps"), ("every mistake, and Prep 4 Cert prepares", "every mistake, Zegwoord practises Dutch words with pictures, Tailcomb coaches you for the US cosmetology exam, and Prep 4 Cert prepares"), ("None of them needs an account or a subscription.", "None of them needs an account."))
rep(F(l, "Do these apps need an account or a subscription?"), "a", ("No account for any of them, and no subscription.", "No account for any of them. Tailcomb and Zegwoord have a free part and a paid plan; the others have no subscription."))
rep(t, "description", ("dogs and farm animals.", "pets, choir and work crews."), ("Apps for a plywood cut list, a new home snag list, food allergy cards, a family binder, noise for sleep, mind-map tasks, WiFi checks", "Apps for plywood cuts, home snags, hot tubs, allergy cards, a talking board, private AI chat, noise for sleep, WiFi checks"))
rep(t, "intro", ("and sort your tasks on a mind map with Arbor.", "keep hot tub water in range with Tub Otter, and sort your tasks on a mind map with Arbor. Talkquilt speaks for people who tap pictures, Choir Stall helps you learn your part, CrewSlip holds and signs off safety talks, and Cumulocalus chats with your own AI models."))
rep(F(t, "Which of these tools have no ads?"), "a", ("Kinlantern, Tagfold and Crack A Fold have no ads.", "Kinlantern, Tagfold, Talkquilt, Tub Otter, Choir Stall, CrewSlip and Crack A Fold have no ads."), ("Color Noiser, Ultimate", "Cumulocalus, Color Noiser, Ultimate"))
rep(F(t, "Where are my records kept?"), "a", ("Kinlantern and Tagfold have", "Kinlantern, Tagfold, Tub Otter and CrewSlip have"))
f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"); print(len(d["apps"]))
