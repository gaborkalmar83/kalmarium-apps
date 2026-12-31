"""One-time: adds First Stairs, live on Google Play since 31 December 2026. Run once: python -I tools/add_2026_12_31.py"""
import json
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; D = Path("C:/dev")
A = [
 dict(id="first-stairs", name="First Stairs", descriptor="knee and hip recovery diary", category="tools", package="com.kalmarium.firststairs", host="firststairs", accent="#C9372C", cat="MedicalApplication",
  hook="Twelve weeks after a knee or hip replacement, drawn as one walking map",
  bullets=["A check-in of about a minute: pain, sleep, walk, photo, note", "Every first gets a wooden signpost with its date", "No account, no ads, the diary stays on your phone"],
  audience="People getting a new knee or hip", price="Free before the operation and for the first 3 days on the map; one payment opens the full map",
  long="First Stairs is a diary for the twelve weeks after a knee or hip replacement, drawn as a walking map. Each day you write down, a red line goes a little further. Before the operation there is a list for home, the hospital bag and your questions for the surgeon. Afterwards you note pain, sleep and how far you walked, and copy in the plan your own physio gave you. You can send a picture of the map to family or make a PDF for your physio. It is not a medical device, it does not choose exercises and it gives no medical advice.",
  who="People who want to look back at how far they came, and the family who follows along.", pick="First Stairs to keep a diary after a knee or hip replacement.",
  tile="A walking map with a red route, a signpost and a small hut", shots=[(1, "The walking map on day 31 in First Stairs"), (2, "The list for home and the hospital bag"), (3, "The daily check-in with pain, sleep and walk")]),
]

AI = set()  # the map is drawn in code
def tile(f):
    """800x450 from the 1024x500 feature picture: a crop at the sides."""
    return Image.open(f).convert("RGB").resize((922, 450), Image.LANCZOS).crop((61, 0, 861, 450))
f = R / "data/apps.json"; d = json.loads(f.read_text("utf-8")); have = {a["id"] for a in d["apps"]}
for a in A:
    s = a["id"]; src = D / a.get("slug", s); o = R / "img" / s; o.mkdir(exist_ok=True); q = R / "img/press" / s; q.mkdir(parents=True, exist_ok=True)
    feat, icon = src / a.get("feat", "store/pictures/play-feature-1024x500.png"), src / a.get("icon", "store/pictures/play-icon-512.png")
    tile(feat).save(o / "tile.webp", quality=82); ic = Image.open(icon).convert("RGB"); ic.resize((192, 192), Image.LANCZOS).save(o / "icon.webp", quality=88)
    ic.resize((512, 512), Image.LANCZOS).quantize(192, dither=Image.Dither.NONE).save(q / "icon-512.png", optimize=True)
    for n, (k, _) in enumerate(a["shots"], 1):
        i = Image.open(src / (k if isinstance(k, str) else f"store/pictures/play-phone/{k}.png")).convert("RGB")
        i.resize((360, round(i.height * 360 / i.width)), Image.LANCZOS).save(o / f"shot-{n}.webp", quality=54); i.resize((720, round(i.height * 720 / i.width)), Image.LANCZOS).save(q / f"screenshot-{n}.jpg", quality=80, optimize=True)
    if s in have: continue
    e = dict(id=s, name=a["name"], descriptor=a["descriptor"], category=a["category"], package=a["package"])
    if a.get("apple"): e["appStore"] = {"id": a["apple"], "url": "https://apps.apple.com/app/id" + a["apple"]}
    e.update(site="https://%s.kalmarium.com/" % a["host"], hook=a["hook"], bullets=a["bullets"], audience=a["audience"], price=a["price"], offerPrice=a.get("paid", "0"), offerCurrency="USD" if a.get("paid") else "EUR",
      schemaType="VideoGame" if a["category"] == "games" else "MobileApplication", applicationCategory=a["cat"], accent=a["accent"], long=a["long"], who=a["who"], pick=a["pick"],
      alt={"icon": a["name"] + " app icon", "tile": a["tile"], "shots": [t for _, t in a["shots"]]}, aiArt=s in AI, video=None, youtube="")
    order = [x["category"] for x in d["apps"]]; d["apps"].insert(len(order) - order[::-1].index(a["category"]), e)
g, l, t = (next(c for c in d["categories"] if c["id"] == x) for x in ("games", "learning", "tools"))
def rep(o, k, *rs):
    for a, b in rs:
        if b in o[k]: continue
        assert o[k].count(a) == 1, (k, a); o[k] = o[k].replace(a, b)
F = lambda c, q: next(x for x in c["faq"] if x["q"] == q)
rep(t, "description", ("choir and work crews.", "choir, crews and knee or hip recovery."))
rep(t, "intro", ("and Cumulocalus chats with your own AI models.", "Cumulocalus chats with your own AI models, and First Stairs is a diary for the weeks after a knee or hip replacement."))
rep(F(t, "Which of these tools have no ads?"), "a", ("CrewSlip and Crack", "CrewSlip, First Stairs and Crack"))
rep(F(t, "Where are my records kept?"), "a", ("Tub Otter and CrewSlip have", "Tub Otter, CrewSlip and First Stairs have"))
f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"); print(len(d["apps"]))
