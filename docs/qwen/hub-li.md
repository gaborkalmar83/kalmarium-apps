# Order hub-li report: Lazy Intercom App Store link

## Changed
- data/apps.json: added `"appStore": {"id": "6846701653", "url": "https://apps.apple.com/app/id6846701653"}` to the `com.kalmarium.lazyintercom` entry, right after `package` (same position as CyberManiac).
- index.html: Lazy Intercom JSON-LD item now `"operatingSystem": "Android, iOS"` with `"sameAs": ["https://apps.apple.com/app/id6846701653"]` after `author` (no gamePlatform, it is a MobileApplication); added the `<a class="app-badge">` App Store badge right after the Play badge in the visible card, alt "Download Lazy Intercom on the App Store".
- tools/index.html: Lazy Intercom is listed there, so made the same two changes (JSON-LD operatingSystem + sameAs; app-badge after the Play badge). No app-badge existed on this page before; used the exact CyberManiac markup from index.html. Shared assets/site.css already styles `.app-badge` and the page links it.

## Tested
- `python -c "import json;json.load(open('data/apps.json',encoding='utf-8'))"` - json ok.
- JSON-LD parse check passed for index.html and tools/index.html (1 block each, valid JSON).
- Parsed both ItemLists back: Lazy Intercom shows "Android, iOS" + the new sameAs; no other app's JSON-LD changed; exactly one new badge link per HTML file.

## Missing or risky
- Per "do not change any other text", the Lazy Intercom Platform spec row (index.html) still reads "Android" and the long description still says "It is Android only" (data/apps.json and tools page body), which now contradicts the App Store badge. Left as-is on purpose; a follow-up order may want to update that wording.