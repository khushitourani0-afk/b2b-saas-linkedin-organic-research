#!/usr/bin/env python3
"""Batch-fetch YouTube transcripts from a manifest list defined below."""
from youtube_transcript_api import YouTubeTranscriptApi

OUTDIR = "research/youtube-transcripts"

# (video_id, title, author, date, slug)
MANIFEST = [
    ("nGPpct0KWbc", "Turn LinkedIn Into a $30M ARR Growth Machine", "Adam Robinson", "unknown", "adam-robinson-linkedin-30m-arr-machine"),
    ("lmFtY9QEZcU", "Adam Robinson's Advice to Build a LinkedIn Founder Brand From 0 to 1", "Adam Robinson", "unknown", "adam-robinson-founder-brand-0-to-1"),
    ("29C2qGyYjzc", "2025 LinkedIn Strategies That Actually Work", "Jasmin Alić", "2025", "jasmin-alic-2025-linkedin-strategies"),
    ("9erUhFEkgX4", "How Jasmin Alic Became LinkedIn's #1 Creator — Personal Brand Secrets", "Jasmin Alić", "2025-04", "jasmin-alic-personal-brand-secrets"),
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
            print(f"FAIL {slug}: {type(e).__name__} {str(e)[:120]}")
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
