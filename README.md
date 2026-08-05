# LinkedIn Organic Content Strategy for B2B SaaS — Research

A research collection on **how B2B SaaS companies and operators build pipeline, brand, and demand through organic (non-paid) LinkedIn content.** I gathered recent content from 10 practitioners who actually do this work — not people who only write about it — and organized it for analysis.

## Why this topic

Organic LinkedIn has become the highest-leverage owned channel in B2B SaaS go-to-market. The buying process now happens in "dark social" — people self-educate via posts, podcasts, and video long before they ever fill out a form — and the platform's algorithm increasingly rewards personal profiles and value-first content over company pages and paid spend. I wanted a primary-source corpus of *how the best practitioners actually do it*, so the strategy can be reverse-engineered from real posts and talks rather than listicles.

## Why these 10 experts

Each was chosen because they **practice the thing they teach** and publish their playbook openly. Together they cover the full stack of the discipline:

| Layer | Expert(s) |
|---|---|
| Demand-gen strategy ("why organic wins") | Chris Walker |
| Personal brand → company / voice & consistency | Dave Gerhardt, Adam Robinson |
| Content systems & repurposing | Justin Welsh |
| Content format theory (zero-click, native) | Amanda Natividad |
| Visual teardowns & positioning content | Anthony Pierri |
| Content-as-growth-engine inside SaaS | Devin Reed |
| Writing craft, hooks & audience psychology | Lara Acosta, Jasmin Alić |
| B2B-specific, conversion-minded content | Tas Bober |

Full rationale and links for each: [`/research/sources.md`](research/sources.md).

## What I collected

- **16 YouTube transcripts** across all 10 experts — pulled programmatically with the free [`youtube-transcript-api`](https://pypi.org/project/youtube-transcript-api/) (no API key needed). → [`/research/youtube-transcripts/`](research/youtube-transcripts/)
- **~60 LinkedIn posts** (≈6 per expert) — captured from publicly accessible post URLs and quoted sources, since LinkedIn blocks automated scraping. Each post is labeled `verbatim` or `captured summary` with its source URL, date, and engagement. → [`/research/linkedin-posts/`](research/linkedin-posts/)
- **Cross-expert synthesis** — recurring themes/frameworks across the whole corpus, with attributions. → [`/research/other/synthesis-key-themes.md`](research/other/synthesis-key-themes.md)
- **Playbook / SOP** — a judgment-based operating playbook built from the research, including sourced recommendations, expert disagreements, rejected ideas, original ideas, weaknesses, and who I would not recommend following as a primary model. → [`/PLAYBOOK.md`](PLAYBOOK.md)

## How transcripts were collected

```bash
pip3 install youtube-transcript-api
# scripts/fetch_transcript.py <video_id> > research/youtube-transcripts/<file>.md
```

The helper script ([`scripts/fetch_transcript.py`](scripts/fetch_transcript.py)) fetches the transcript for a given video ID and writes a Markdown file with metadata + the full text.

## Repo structure

```
research/
  sources.md              # the 10 experts: links, dates, annotations
  linkedin-posts/         # posts organized by author (one folder each)
  youtube-transcripts/    # transcripts organized by video
  other/                  # frameworks, playbooks, extra materials
scripts/
  fetch_transcript.py     # YouTube transcript fetcher
```

## Status

✅ Collection complete: 10 experts · ~60 LinkedIn posts · 16 YouTube transcripts · 1 synthesis.

✅ Playbook / SOP complete: see [`/PLAYBOOK.md`](PLAYBOOK.md) for the final operating recommendations and independent judgment sections. See the coverage map at the bottom of [`/research/sources.md`](research/sources.md). Built up over a series of small commits (sources → transcripts in batches → LinkedIn posts in batches → synthesis → playbook), not one giant drop.

## A note on accuracy

This is a *research corpus*, not a fact-checked publication. Follower counts, revenue figures, and titles reflect what public sources reported at collection time (June 2026) and may be approximate. Every item notes where it came from so claims can be traced back to the source.
