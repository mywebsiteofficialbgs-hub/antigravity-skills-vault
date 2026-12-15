#!/usr/bin/env python3
"""
LOKKHOJ YouTube Research Helper (yt_research.py)
Adapted from Mohcen56/ytb-research-skills (MIT, Copyright (c) 2026 Mo)
and opus-pro/reel-runbook scout.py (MIT, Copyright (c) 2026 reel-runbook contributors).

Uses yt-dlp (no API key required) to fetch channel video lists with outlier
multipliers (views / median_views) and clean video transcripts for research.
"""

import argparse
import json
import statistics
import subprocess
import sys
from pathlib import Path


def run_ytdlp_json(args: list[str]) -> list[dict]:
    """Run yt-dlp with --dump-json and return parsed JSON objects."""
    cmd = [sys.executable, "-m", "yt_dlp", "--no-warnings", "--ignore-errors", "--dump-json", *args]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    items: list[dict] = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            items.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return items


def cmd_outliers(channel_url: str, limit: int, out_path: Path | None) -> int:
    """Scan recent videos on a channel and rank by outlier multiplier vs median views."""
    items = run_ytdlp_json(["--flat-playlist", "--playlist-end", str(limit), channel_url])
    videos = [v for v in items if isinstance(v.get("view_count"), (int, float)) and v["view_count"] > 0]
    if not videos:
        print("No videos with view counts found (check URL or yt-dlp).", file=sys.stderr)
        return 1

    median_views = statistics.median(v["view_count"] for v in videos) or 1
    ranked = sorted(videos, key=lambda v: v["view_count"] / median_views, reverse=True)

    rows = []
    for v in ranked:
        mult = round(v["view_count"] / median_views, 2)
        rows.append({
            "title": v.get("title", ""),
            "id": v.get("id", ""),
            "url": v.get("url") or f"https://www.youtube.com/watch?v={v.get('id', '')}",
            "views": int(v["view_count"]),
            "outlier_x": mult,
            "duration_s": v.get("duration"),
        })

    if out_path:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps({"median_views": median_views, "videos": rows}, indent=2), encoding="utf-8")

    print(f"Median views ({len(rows)} videos): {int(median_views):,}")
    for r in rows[:15]:
        print(f"  {r['outlier_x']:>5.2f}x | {r['views']:>10,} views | {r['title']} ({r['url']})")
    return 0


def cmd_transcript(video_url: str, lang: str, out_path: Path | None) -> int:
    """Fetch subtitles/auto-captions via yt-dlp without downloading video."""
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        cmd = [
            sys.executable,
            "-m",
            "yt_dlp",
            "--no-warnings",
            "--skip-download",
            "--write-subs",
            "--write-auto-subs",
            "--sub-langs",
            f"{lang},en,hi",
            "--sub-format",
            "vtt",
            "-o",
            str(Path(tmp) / "%(id)s.%(ext)s"),
            video_url,
        ]
        subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        vtts = list(Path(tmp).glob("*.vtt"))
        if not vtts:
            print("No subtitles found for this video.", file=sys.stderr)
            return 1
        text = vtts[0].read_text(encoding="utf-8", errors="replace")
        if out_path:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(text, encoding="utf-8")
            print(f"Saved transcript to {out_path}")
        else:
            print(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="LOKKHOJ YouTube research helper (yt-dlp).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_out = sub.add_parser("outliers", help="Rank channel videos by outlier multiplier vs median")
    p_out.add_argument("url", help="Channel URL or handle URL")
    p_out.add_argument("--limit", type=int, default=30)
    p_out.add_argument("--out", type=Path, default=None)

    p_tr = sub.add_parser("transcript", help="Fetch VTT transcript for a video")
    p_tr.add_argument("url", help="YouTube video URL")
    p_tr.add_argument("--lang", default="hi")
    p_tr.add_argument("--out", type=Path, default=None)

    args = parser.parse_args()
    if args.cmd == "outliers":
        return cmd_outliers(args.url, args.limit, args.out)
    if args.cmd == "transcript":
        return cmd_transcript(args.url, args.lang, args.out)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
