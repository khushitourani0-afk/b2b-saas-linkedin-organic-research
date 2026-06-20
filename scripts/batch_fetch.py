#!/usr/bin/env python3
"""Batch-fetch YouTube transcripts from a manifest list defined below."""
from youtube_transcript_api import YouTubeTranscriptApi

OUTDIR = "research/youtube-transcripts"

# (video_id, title, author, date, slug)
MANIFEST = [
    ("bGbPr6Z473o", "Dave Gerhardt's Top Advice on Building a Founder Brand in 2025", "Dave Gerhardt", "2025", "dave-gerhardt-founder-brand-2025"),
    ("Pm8VAqFG4jA", "How Dave Gerhardt Built a B2B Audience of 200,000+", "Dave Gerhardt", "unknown", "dave-gerhardt-200k-audience"),
    ("t6Yxdw-Sid4", "How to Win with Zero-Click Content", "Amanda Natividad", "unknown", "amanda-natividad-zero-click-content"),
    ("0jDEfShf3mc", "B2B Content Growth: The Real Strategy for Today", "Devin Reed", "unknown", "devin-reed-b2b-content-growth"),
    ("mu72K4ezJk0", "Why executives should hit record: leveraging video on LinkedIn", "Devin Reed", "unknown", "devin-reed-executives-video-linkedin"),
    ("wxXj3ZfVs10", "LinkedIn Plays It Too Safe — Tas Bober on B2B Content", "Tas Bober", "unknown", "tas-bober-linkedin-plays-it-too-safe"),
]


def fmt_ts(seconds):
    s = int(seconds); h, rem = divmod(s, 3600); m, sec = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{sec:02d}" if h else f"{m:d}:{sec:02d}"


def main():
    api = YouTubeTranscriptApi()
    ok, fail = [], []
    for vid, title, author, date, slug in MANIFEST:
        url = f"https://www.youtube.com/watch?v={vid}"
        try:
            tr = api.fetch(vid)
        except Exception as e:
            fail.append((slug, type(e).__name__, str(e)[:120]))
            print(f"FAIL {slug}: {type(e).__name__}")
            continue
        lines = [
            f"# {title}", "",
            f"- **Channel/Author:** {author}",
            f"- **Video:** {url}",
            f"- **Published:** {date}",
            f"- **Source:** YouTube captions via youtube-transcript-api (collected 2026-06)",
            "", "---", "", "## Transcript", "",
        ]
        for s in tr:
            t = s.text.replace("\n", " ").strip()
            if t:
                lines.append(f"`[{fmt_ts(s.start)}]` {t}")
        path = f"{OUTDIR}/{slug}.md"
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        ok.append((slug, len(tr)))
        print(f"OK   {slug}: {len(tr)} segments")
    print("\n=== summary ===")
    print(f"ok: {len(ok)}  fail: {len(fail)}")
    for s, n in ok:
        print(f"  ✅ {s} ({n})")
    for s, e, m in fail:
        print(f"  ❌ {s} [{e}] {m}")


if __name__ == "__main__":
    main()
