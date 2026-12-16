"""Save one YouTube video's details, captions and preview frames for research, slowly.

Usage: python competitor_research/study_video.py <channel_handle> <video_id> [--deep]
  without --deep: details only (title, views, length, date)  -> raw/videos/<id>/meta.json
  with --deep:    also English captions (transcript.txt) and preview-frame sheets (frames_*.jpg)
One attempt per request, no retries: a failure is written to meta.json as inaccessible.
"""
import json, re, subprocess, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).parent / "raw" / "videos"
KEEP = ("id", "title", "view_count", "like_count", "comment_count", "duration", "upload_date", "description", "channel")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=30).read()


def vtt_to_text(vtt):
    lines = []
    for line in vtt.splitlines():
        line = re.sub(r"<[^>]+>", "", line).strip()
        if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:")): continue
        if not lines or lines[-1] != line: lines.append(line)
    return " ".join(lines)


def main(handle, vid, deep):
    out = ROOT / vid
    out.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["yt-dlp", "-J", "--no-warnings", "--retries", "0", "--extractor-retries", "0",
                        f"https://www.youtube.com/shorts/{vid}"], capture_output=True, text=True, timeout=120)
    if r.returncode or not r.stdout.strip():
        (out / "meta.json").write_text(json.dumps({"id": vid, "handle": handle, "inaccessible": r.stderr.strip()[-300:]}, indent=1))
        print(vid, "inaccessible"); return
    d = json.loads(r.stdout)
    meta = {k: d.get(k) for k in KEEP} | {"handle": handle}
    if deep:
        time.sleep(3)
        caps = d.get("subtitles") or {}
        auto = d.get("automatic_captions") or {}
        track = next((t for k in ("en", "en-US", "en-GB") for t in caps.get(k, []) if t["ext"] == "vtt"), None) \
            or next((t for k in ("en-orig", "en") for t in auto.get(k, []) if t["ext"] == "vtt"), None)
        try:
            if not track: raise LookupError("no English captions")
            text = vtt_to_text(fetch(track["url"]).decode())
            (out / "transcript.txt").write_text(text)
            meta["transcript"] = "ok" if text else "empty (no speech detected)"
        except Exception as e:
            meta["transcript"] = f"unavailable: {e}"
        sb = next((f for f in d["formats"] if f["format_id"] == "sb0"), None) or \
            next((f for f in d["formats"] if f["format_id"].startswith("sb")), None)
        try:
            if not sb: raise LookupError("no preview frames")
            for i, frag in enumerate(sb["fragments"]):
                time.sleep(1)
                (out / f"frames_{i}.jpg").write_bytes(fetch(frag["url"]))
            meta["frames"] = f"{len(sb['fragments'])} sheet(s) of {sb['rows']}x{sb['columns']}"
        except Exception as e:
            meta["frames"] = f"unavailable: {e}"
    (out / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    print(vid, meta.get("view_count"), meta.get("transcript", ""), meta.get("frames", ""), meta.get("title"))


if __name__ == "__main__":
    assert vtt_to_text("WEBVTT\n\n00:00.000 --> 00:01.000\nin this <c>town</c>\n\n00:01.000 --> 00:02.000\nin this town\n") == "in this town"
    main(sys.argv[1], sys.argv[2], "--deep" in sys.argv)
