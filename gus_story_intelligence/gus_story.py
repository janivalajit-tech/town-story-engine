"""GUS TOWN story tool: idea sparks, originality check, idea library.

  python gus_story_intelligence/gus_story.py seeds [n]          random sparks for brainstorming
  python gus_story_intelligence/gus_story.py check "<text>"     closest GUS TOWN stories and competitor titles
  python gus_story_intelligence/gus_story.py check-all          refresh auto_matches for every story in story_db.json
  python gus_story_intelligence/gus_story.py library            write IDEA_LIBRARY.md from story_db.json

The checker only finds candidates by shared meaningful words. A person (or Claude) decides, see ORIGINALITY.md.
"""
import glob, json, math, random, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
DB = HERE / "story_db.json"
COMP = HERE.parent / "competitor_research" / "raw"

STOP = set("""a an the and or but if then so of to in on at by for with from into over under up down out off is are was were
be been being am i me my you your he him his she her it its we our they them their this that these those there here
what when where who why how which all any every each no not only just very too can could will would should do does did
has have had get gets got make makes made one two three day days new more most some than as about after before again
gus gus's town world school story roblox shorts usa robloxstory rblx inthistown part never always""".split())
# Words that mean the same premise. shortcut: hand-made list, grow it when a check misses an obvious match.
SAME = {"lie": "lie", "lies": "lie", "lying": "lie", "liar": "lie", "lied": "lie", "swap": "swap", "swapped": "swap",
        "sneeze": "sneeze", "sneezes": "sneeze", "clone": "copy", "clones": "copy", "copy": "copy", "copies": "copy",
        "shrink": "shrink", "shrinks": "shrink", "shrank": "shrink", "tiny": "shrink", "disappear": "vanish",
        "disappeared": "vanish", "vanish": "vanish", "vanished": "vanish", "invisible": "vanish",
        "upside": "upsidedown", "ceiling": "upsidedown"}


def words(text):
    out = []
    for w in re.findall(r"[a-z']+", re.sub(r"#\S+", " ", text.lower())):
        w = w.strip("'")
        if w.endswith("'s"): w = w[:-2]
        w = SAME.get(w, w)
        if len(w) > 2 and w not in STOP:
            out.append(w[:-1] if w.endswith("s") and not w.endswith("ss") and len(w) > 4 else w)
    return set(out)


def load_db():
    return json.loads(DB.read_text())


def corpus():
    """[(source, label, words)] for every competitor title and every GUS TOWN story."""
    items = []
    for f in sorted(glob.glob(str(COMP / "*_shorts.json")) + glob.glob(str(COMP / "*_videos.json"))):
        handle = Path(f).name.rsplit("_", 1)[0]
        for e in (json.loads(Path(f).read_text()) or {}).get("entries") or []:
            if e.get("title"):
                items.append((f"competitor @{handle}", f'{e["title"]} (youtu.be/{e["id"]})', words(e["title"])))
    for s in load_db()["stories"]:
        items.append(("GUS TOWN " + s["id"], s["title"], words(" ".join([s["title"], s["premise"], s.get("twist", "")]))))
    return items


def score(a, b, idf):
    """Shared meaning, normalised by the shorter text (titles are short)."""
    shared = a & b
    if not shared: return 0.0, shared
    w = lambda s: sum(idf.get(x, 1.0) for x in s)
    return w(shared) / min(w(a), w(b)), shared


def matches(text, skip_id=None, top=6, floor=0.34):
    items = corpus()
    df = Counter(x for _, _, ws in items for x in ws)
    idf = {x: math.log(len(items) / n) for x, n in df.items()}
    q = words(text)
    res = []
    for src, label, ws in items:
        if skip_id and src.endswith(" " + skip_id): continue
        s, shared = score(q, ws, idf)
        # one shared word only counts if it's rare (in 3 texts or fewer), e.g. "bottomless", not "mom"
        if s >= floor and (len(shared) >= 2 or (len(ws) <= 2 and df[next(iter(shared))] <= 3)):
            res.append((round(s, 2), src, label, sorted(shared)))
    return sorted(res, reverse=True)[:top]


def cmd_check(text):
    res = matches(text)
    if not res: print("No close matches found by shared words. Still judge it by hand (ORIGINALITY.md)."); return
    for s, src, label, shared in res:
        print(f"{s:.2f}  {src:28}  {label}\n      shared: {', '.join(shared)}")


def cmd_check_all():
    db = load_db()
    for s in db["stories"]:
        s["auto_matches"] = [f"{sc:.2f} {src}: {label} [shared: {', '.join(sh)}]"
                             for sc, src, label, sh in matches(" ".join([s["title"], s["premise"], s.get("twist", "")]), skip_id=s["id"])]
    DB.write_text(json.dumps(db, indent=1, ensure_ascii=False) + "\n")
    print(f"auto_matches refreshed for {len(db['stories'])} stories")


def cmd_seeds(n):
    db = load_db()
    sp = db["spark_lists"]
    for _ in range(n):
        print(f"- {random.choice(sp['categories'])} | {random.choice(sp['places'])} | Gus + {random.choice(sp['cast'])} | "
              f"{random.choice(sp['kid_moments'])} | {random.choice(sp['engine_moves'])}")


def cmd_library():
    db = load_db()
    lines = ["# GUS TOWN idea library", "",
             "Generated from `story_db.json` by `gus_story.py library`. Edit the JSON, not this file.", "",
             "| id | title | category | originality | status |", "|---|---|---|---|---|"]
    for s in db["stories"]:
        lines.append(f"| {s['id']} | {s['title']} | {s['category']} | {s['originality']['verdict']} | {s['status']} |")
    for s in db["stories"]:
        o = s["originality"]
        lines += ["", f"## {s['id']}. {s['title']}", "",
                  f"**Category:** {s['category']} · **Characters:** {', '.join(s['characters'])} · **Engine:** {s['engine']}", "",
                  s["premise"], "",
                  f"- **Opening:** {s['opening']}", f"- **Conflict:** {s['conflict']}", f"- **Twist:** {s['twist']}",
                  f"- **Ending:** {s['ending']}", f"- **Major events:** {'; '.join(s['major_events'])}",
                  f"- **Comedy:** {', '.join(s['comedy'])}",
                  f"- **Originality:** {o['verdict']}. {o['reason']}"]
        if s.get("similarity_warnings"):
            lines.append("- **Similarity warnings:** " + " ".join(s["similarity_warnings"]))
        lines.append(f"- **Status:** {s['status']}")
    (HERE / "IDEA_LIBRARY.md").write_text("\n".join(lines) + "\n")
    print("wrote IDEA_LIBRARY.md")


if __name__ == "__main__":
    assert words("Lies and LYING #roblox") == {"lie"} and words("Every Liar's Cookies") == {"lie", "cookie"}
    assert score({"lie", "floor"}, {"lie", "monster"}, {})[0] == 0.5
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else "help"), sys.argv[2:]
    if cmd == "check": cmd_check(" ".join(args))
    elif cmd == "check-all": cmd_check_all()
    elif cmd == "seeds": cmd_seeds(int(args[0]) if args else 5)
    elif cmd == "library": cmd_library()
    else: print(__doc__)
