"""List each competitor channel's most popular Shorts and long videos (title, views).

Reads YouTube's own "Popular" sort on the channel's Shorts and Videos tabs.
Usage: python competitor_research/scrape_popular.py  -> competitor_research/raw/popular.json
"""
import json, re, sys, urllib.request
from pathlib import Path

HANDLES = ["JTRoStories", "TeamDeam", "micaroblox22", "Ashyyy-", "Jenitsuu", "SpokStories",
           "fluppzzyy", "disnats67", "MikoWorldStories", "robokenn", "AuraaRobloxx"]
HDR = {"Accept-Language": "en-US,en", "User-Agent": "Mozilla/5.0"}


def get(url, body=None):
    req = urllib.request.Request(url, data=body and json.dumps(body).encode(), headers={**HDR, "Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=30).read().decode()


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)


def views(text):
    """'1.2M views' -> 1200000; shortcut: English abbreviations only, fine with Accept-Language en-US."""
    m = re.match(r"([\d.,]+)\s*([KMB]?)", (text or "").replace(",", ""))
    if not m: return None
    return int(float(m.group(1)) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2)])


def items(data, tab):
    out = []
    for d in walk(data):
        if "shortsLockupViewModel" in d:
            s = d["shortsLockupViewModel"]
            vid = next((x["videoId"] for x in walk(s) if "videoId" in x and isinstance(x["videoId"], str)), None)
            om = s.get("overlayMetadata", {})
            out.append({"id": vid, "title": om.get("primaryText", {}).get("content"),
                        "views_text": om.get("secondaryText", {}).get("content")})
        elif "videoRenderer" in d:
            v = d["videoRenderer"]
            out.append({"id": v.get("videoId"), "title": "".join(r["text"] for r in v.get("title", {}).get("runs", [])),
                        "views_text": v.get("viewCountText", {}).get("simpleText"),
                        "length": v.get("lengthText", {}).get("simpleText"),
                        "published": v.get("publishedTimeText", {}).get("simpleText")})
        elif "lockupViewModel" in d and tab == "videos":
            l = d["lockupViewModel"]
            texts = [x["content"] for x in walk(l.get("metadata", {})) if isinstance(x.get("content"), str)]
            out.append({"id": l.get("contentId"), "title": texts[0] if texts else None,
                        "views_text": next((t for t in texts if "view" in t), None),
                        "published": next((t for t in texts if "ago" in t), None)})
    seen, uniq = set(), []
    for i in out:
        if i["id"] and i["id"] not in seen:
            seen.add(i["id"]); i["views"] = views(i["views_text"]); uniq.append(i)
    return uniq


def popular(handle, tab):
    html = get(f"https://www.youtube.com/@{handle}/{tab}")
    data = json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>", html).group(1))
    ver = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html).group(1)
    chip = next((d["chipViewModel"] for d in walk(data) if d.get("chipViewModel", {}).get("text") == "Popular"), None)
    if chip:  # channels with few uploads have no sort chips: the page itself is everything
        token = chip["tapCommand"]["innertubeCommand"]["continuationCommand"]["token"]
        data = json.loads(get("https://www.youtube.com/youtubei/v1/browse?prettyPrint=false",
                              {"context": {"client": {"clientName": "WEB", "clientVersion": ver, "hl": "en", "gl": "US"}},
                               "continuation": token}))
    return items(data, tab)


if __name__ == "__main__":
    res = {}
    for h in HANDLES:
        res[h] = {}
        for tab in ("shorts", "videos"):
            try:
                res[h][tab] = popular(h, tab)
            except Exception as e:  # a missing tab (no long videos) is normal
                res[h][tab] = []
                print(h, tab, "unavailable:", type(e).__name__, e, file=sys.stderr)
        print(h, {t: len(v) for t, v in res[h].items()}, file=sys.stderr)
    out = Path(__file__).parent / "raw" / "popular.json"
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False))
    assert views("1.2M views") == 1200000 and views("850K views") == 850000 and views("12 views") == 12
