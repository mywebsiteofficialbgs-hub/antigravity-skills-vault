"""Export a studio project.json timeline to DaVinci Resolve-compatible CMX 3600 EDL and FCPXML v1.10."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from xml.sax.saxutils import escape


def _tc(sec: float, fps: int) -> str:
    total_frames = max(0, int(round(sec * fps)))
    ff = total_frames % fps
    ss = (total_frames // fps) % 60
    mm = (total_frames // (fps * 60)) % 60
    hh = total_frames // (fps * 3600)
    return f"{hh:02d}:{mm:02d}:{ss:02d}:{ff:02d}"


def export_edl(project: dict, out_path: Path, fps: int = 60) -> None:
    lines = [f"TITLE: {project.get('name', 'STUDIO_PROJECT')}", "FCM: NON-DROP FRAME", ""]
    rec = 0.0
    for idx, sc in enumerate(project.get("scenes", []), start=1):
        dur = float(sc.get("duration", 0.0))
        src_in = float(sc.get("src_in", 0.0))
        reel = f"{sc.get('id', f'SC{idx:02d}')[:8]:<8}"
        lines.append(f"{idx:03d}  {reel} V     C        {_tc(src_in, fps)} {_tc(src_in + dur, fps)} {_tc(rec, fps)} {_tc(rec + dur, fps)}")
        if sc.get("media"):
            lines.append(f"* FROM CLIP NAME: {Path(sc['media']).name}")
        rec += dur
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def export_fcpxml(project: dict, out_path: Path, width: int = 1080, height: int = 1920, fps: int = 60) -> None:
    scenes = project.get("scenes", [])
    total_dur = sum(float(s.get("duration", 0.0)) for s in scenes)
    resources = [f'    <format id="r1" name="FFVideoFormat{width}x{height}p{fps}" frameDuration="1/{fps}s" width="{width}" height="{height}"/>']
    spine_items = []
    offset = 0.0
    for idx, sc in enumerate(scenes, start=1):
        dur = float(sc.get("duration", 0.0))
        rid = f"a{idx}"
        name = escape(sc.get("name", f"Scene_{idx}"))
        media = sc.get("media", "")
        src_uri = Path(media).resolve().as_uri() if media else ""
        resources.append(
            f'    <asset id="{rid}" name="{name}" src="{escape(src_uri)}" start="0s" duration="{dur:.4f}s" hasVideo="1" hasAudio="1"/>'
        )
        spine_items.append(
            f'          <asset-clip name="{name}" ref="{rid}" offset="{offset:.4f}s" duration="{dur:.4f}s" start="0s" format="r1"/>'
        )
        offset += dur
    xml = "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<!DOCTYPE fcpxml>',
        '<fcpxml version="1.10">',
        '  <resources>',
        *resources,
        '  </resources>',
        '  <library>',
        f'    <event name="{escape(project.get("name", "Studio Event"))}">',
        f'      <project name="{escape(project.get("name", "Studio Timeline"))}">',
        f'        <sequence format="r1" duration="{total_dur:.4f}s" tcStart="0s" tcFormat="NDF">',
        '          <spine>',
        *spine_items,
        '          </spine>',
        '        </sequence>',
        '      </project>',
        '    </event>',
        '  </library>',
        '</fcpxml>',
    ])
    out_path.write_text(xml + "\n", encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--project", required=True)
    p.add_argument("--out-dir", default=None)
    p.add_argument("--fps", type=int, default=60)
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    args = p.parse_args()
    proj_path = Path(args.project)
    proj = json.loads(proj_path.read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir) if args.out_dir else proj_path.parent / "renders"
    out_dir.mkdir(parents=True, exist_ok=True)
    edl = out_dir / f"{proj.get('name', 'timeline')}.edl"
    fcpxml = out_dir / f"{proj.get('name', 'timeline')}.fcpxml"
    export_edl(proj, edl, args.fps)
    export_fcpxml(proj, fcpxml, args.width, args.height, args.fps)
    print(f"Exported EDL:    {edl}")
    print(f"Exported FCPXML: {fcpxml}")
