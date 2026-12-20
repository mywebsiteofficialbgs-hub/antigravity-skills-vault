"""Scaffold a new video production project following studio standards."""
from __future__ import annotations

import argparse
import csv
import json
from datetime import date
from pathlib import Path

DEFAULT_LOOKS = {
    "poster": {
        "palette": {"paper": "#F5EFE6", "ink": "#141210", "accent": "#D94E1F", "deep": "#7A250C", "dark_breathing": "#12100E"},
        "fonts": {"display": "impact.ttf", "body": "seguisb.ttf", "mono": "consola.ttf", "devanagari": "NirmalaB.ttf"},
        "audio": {"voice_profile": "voice_03_voxcpm2_deep_baritone", "music_mode": "foley_only", "bpm": 120.0, "key": "D minor", "target_lufs": -14.0, "true_peak_dbtp": -1.0, "voice_clearance_db": 12.0},
    },
    "documentary": {
        "palette": {"paper": "#F3ECE0", "ink": "#1B1917", "accent": "#B83227", "deep": "#5E1611", "dark_breathing": "#141210"},
        "fonts": {"display": "georgiab.ttf", "body": "seguisb.ttf", "mono": "consola.ttf", "devanagari": "NirmalaB.ttf"},
        "audio": {"voice_profile": "voice_03_voxcpm2_deep_baritone", "music_mode": "ambient_bed", "bpm": 96.0, "key": "A minor", "target_lufs": -14.0, "true_peak_dbtp": -1.0, "voice_clearance_db": 13.0},
    },
    "explainer": {
        "palette": {"paper": "#F7F3EB", "ink": "#19191A", "accent": "#2C6E49", "deep": "#1B4332", "dark_breathing": "#121514"},
        "fonts": {"display": "ariblk.ttf", "body": "seguisb.ttf", "mono": "consolab.ttf", "devanagari": "NirmalaB.ttf"},
        "audio": {"voice_profile": "voice_03_voxcpm2_deep_baritone", "music_mode": "continuous_beat", "bpm": 118.0, "key": "F minor", "target_lufs": -14.0, "true_peak_dbtp": -1.0, "voice_clearance_db": 12.0},
    },
    "motivational": {
        "palette": {"paper": "#121010", "ink": "#F6F1E7", "accent": "#E88D2A", "deep": "#8A4A08", "dark_breathing": "#0B0A0A"},
        "fonts": {"display": "impact.ttf", "body": "bahnschrift.ttf", "mono": "consola.ttf", "devanagari": "NirmalaB.ttf"},
        "audio": {"voice_profile": "voice_03_voxcpm2_deep_baritone", "music_mode": "continuous_beat", "bpm": 126.0, "key": "E minor", "target_lufs": -14.0, "true_peak_dbtp": -1.0, "voice_clearance_db": 11.0},
    },
}


def scaffold(name: str, base_dir: Path, mode: str, width: int, height: int, fps: int) -> Path:
    proj = base_dir / name
    for sub in ["assets/photos", "assets/3d", "assets/ai_clips", "assets/audio", "scripts", "renders/drafts", "renders/final", "qc"]:
        (proj / sub).mkdir(parents=True, exist_ok=True)
    preset = DEFAULT_LOOKS.get(mode, DEFAULT_LOOKS["documentary"])
    look = {
        "look_id": f"{name}_{mode}",
        "genre": mode if mode in ("explainer",) else f"{mode}_project",
        "palette": preset["palette"],
        "fonts": preset["fonts"],
        "editorial": {"masthead": name.replace("_", " ").upper(), "cta_pill": "", "photo_shape": "octagon", "transitions": ["blur_cut", "circle_aperture", "step_back"]},
        "video": {"width": width, "height": height, "fps": fps, "safe_zone": {"left": 72, "right": 1008, "top": 180, "bottom": 1600}},
        "audio": preset["audio"],
    }
    (proj / "look.json").write_text(json.dumps(look, indent=2), encoding="utf-8")
    (proj / "project.json").write_text(json.dumps({
        "name": name,
        "created": str(date.today()),
        "mode": mode,
        "voice_rules": {"allow_piper_tts": False, "lokkhoj_voice_profile": "voice_03_voxcpm2_deep_baritone"},
        "scenes": [],
        "audio_cues": [],
    }, indent=2), encoding="utf-8")
    credits = proj / "asset_credits.csv"
    if not credits.exists():
        with credits.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(["asset_file", "type", "source_url", "author", "license", "attribution_required", "date_retrieved"])
    sources = proj / "research_sources.md"
    if not sources.exists():
        sources.write_text(f"# Research Sources — {name}\n\n| # | Claim / Statistic | Primary Source | URL / Record | Verified Date |\n|---|---|---|---|---|\n", encoding="utf-8")
    print(f"Scaffolded project: {proj}")
    return proj


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("--base-dir", default=r"S:\VIDEO_STUDIO_PROJECTS")
    p.add_argument("--mode", default="documentary", choices=list(DEFAULT_LOOKS))
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    p.add_argument("--fps", type=int, default=60)
    args = p.parse_args()
    scaffold(args.name, Path(args.base_dir), args.mode, args.width, args.height, args.fps)
