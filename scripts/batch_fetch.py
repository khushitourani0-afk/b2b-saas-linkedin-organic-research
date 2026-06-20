#!/usr/bin/env python3
"""Batch-fetch YouTube transcripts from a manifest list defined below."""
import re
from youtube_transcript_api import YouTubeTranscriptApi

OUTDIR = "research/youtube-transcripts"

# (video_id, title, author, date, slug)
MANIFEST = [
    ("m_AQfKsUAwQ", "How to grow on LinkedIn in 2025 with this 3-step system", "Justin Welsh", "2024-08", "justin-welsh-3-step-system"),
    ("9mOwplVXUC4", "How Chris Walker used personal brand and LinkedIn to scale Refine Labs", "Chris Walker", "unknown", "chris-walker-personal-brand-linkedin"),
    ("7iVrGQsvqRw", "Content Flywheel: A Game-Changing Strategy", "Chris Walker", "2024-01", "chris-walker-content-flywheel"),
    ("DaxRlFOOITU", "The Best LinkedIn Content Strategy for 2025", "Lara Acosta", "2025-02", "lara-acosta-best-linkedin-content-2025"),
    ("Gz_Z5ZQTvzI", "How to Grow Fast and Convert on LinkedIn in 2026", "Lara Acosta", "2025-11", "lara-acosta-grow-convert-2026"),
    ("0OtTo6yMmZk", "The Fletch $100K/Month LinkedIn Content Playbook", "Anthony Pierri & Robert Kaminski", "unknown", "anthony-pierri-fletch-linkedin-playbook"),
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
