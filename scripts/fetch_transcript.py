#!/usr/bin/env python3
"""Fetch a YouTube transcript and write it as a Markdown file.

Uses youtube-transcript-api (free, no API key).

Usage:
    pip3 install youtube-transcript-api
    python3 scripts/fetch_transcript.py <video_id_or_url> \
        --title "Video title" --author "Channel" --date "YYYY-MM-DD" \
        --out research/youtube-transcripts/<file>.md
"""
import argparse
import re
import sys

from youtube_transcript_api import YouTubeTranscriptApi


def extract_id(s: str) -> str:
    m = re.search(r"(?:v=|youtu\.be/|/shorts/|/embed/)([A-Za-z0-9_-]{11})", s)
    return m.group(1) if m else s


def fmt_ts(seconds: float) -> str:
    s = int(seconds)
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{sec:02d}" if h else f"{m:d}:{sec:02d}"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--title", default="")
    p.add_argument("--author", default="")
    p.add_argument("--date", default="")
    p.add_argument("--out", default="")
    p.add_argument("--no-timestamps", action="store_true")
    args = p.parse_args()

    vid = extract_id(args.video)
    api = YouTubeTranscriptApi()
    transcript = api.fetch(vid)
    url = f"https://www.youtube.com/watch?v={vid}"

    lines = [
        f"# {args.title or vid}",
        "",
        f"- **Channel/Author:** {args.author or 'unknown'}",
        f"- **Video:** {url}",
        f"- **Published:** {args.date or 'unknown'}",
        f"- **Source:** YouTube auto/manual captions via youtube-transcript-api",
        "",
        "---",
        "",
        "## Transcript",
        "",
    ]
    for snip in transcript:
        text = snip.text.replace("\n", " ").strip()
        if not text:
            continue
        if args.no_timestamps:
            lines.append(text)
        else:
            lines.append(f"`[{fmt_ts(snip.start)}]` {text}")
    body = "\n".join(lines) + "\n"

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(body)
        print(f"wrote {args.out} ({len(transcript)} segments)")
    else:
        sys.stdout.write(body)
    return 0


if __name__ == "__main__":
    sys.exit(main())
