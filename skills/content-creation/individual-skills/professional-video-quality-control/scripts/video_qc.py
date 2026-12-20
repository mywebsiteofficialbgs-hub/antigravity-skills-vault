"""Automated frame-by-frame & audio quality-control analyzer for rendered videos.

Outputs:
- qc_report.json
- qc_report.md
- contact_sheet.jpg
- start_end_strip.jpg
- frame_delta_graph.png
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FFMPEG_BIN = r"S:\ffmpeg\bin\ffmpeg.exe" if Path(r"S:\ffmpeg\bin\ffmpeg.exe").exists() else "ffmpeg"
FFPROBE_BIN = r"S:\ffmpeg\bin\ffprobe.exe" if Path(r"S:\ffmpeg\bin\ffprobe.exe").exists() else "ffprobe"


def _load_font(size: int = 18) -> ImageFont.FreeTypeFont:
    for p in [r"C:\Windows\Fonts\consola.ttf", r"C:\Windows\Fonts\arial.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def probe_media(video_path: Path) -> dict:
    r = subprocess.run(
        [FFPROBE_BIN, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(video_path)],
        capture_output=True, text=True, check=True,
    )
    data = json.loads(r.stdout)
    v_stream = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    a_stream = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    fmt = data.get("format", {})
    fps_str = v_stream.get("r_frame_rate", "0/1") if v_stream else "0/1"
    num, den = fps_str.split("/")
    fps = float(num) / max(1.0, float(den))
    return {
        "duration_s": float(fmt.get("duration", 0.0)),
        "size_mb": round(int(fmt.get("size", 0)) / (1024 * 1024), 2),
        "video": None if not v_stream else {
            "codec": v_stream.get("codec_name"),
            "pix_fmt": v_stream.get("pix_fmt"),
            "width": int(v_stream.get("width", 0)),
            "height": int(v_stream.get("height", 0)),
            "fps": round(fps, 3),
            "duration_s": float(v_stream.get("duration", fmt.get("duration", 0.0))),
        },
        "audio": None if not a_stream else {
            "codec": a_stream.get("codec_name"),
            "sample_rate": int(a_stream.get("sample_rate", 0)),
            "channels": int(a_stream.get("channels", 0)),
            "duration_s": float(a_stream.get("duration", fmt.get("duration", 0.0))),
        },
    }


def measure_loudness(video_path: Path) -> dict:
    r = subprocess.run(
        [FFMPEG_BIN, "-i", str(video_path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    txt = r.stderr
    m_i = re.search(r"Integrated loudness:\s*I:\s*(-?\d+\.?\d*)\s*LUFS", txt)
    m_lra = re.search(r"Loudness range:\s*LRA:\s*(-?\d+\.?\d*)\s*LU", txt)
    m_pk = re.search(r"True peak:\s*Peak:\s*(-?\d+\.?\d*)\s*dBFS", txt)
    return {
        "integrated_lufs": float(m_i.group(1)) if m_i else None,
        "lra_lu": float(m_lra.group(1)) if m_lra else None,
        "true_peak_dbtp": float(m_pk.group(1)) if m_pk else None,
    }


def draw_delta_graph(deltas: list[float], fps: float, planned_cuts: list[float], out_path: Path, threshold: float) -> None:
    w, h = 1200, 320
    img = Image.new("RGB", (w, h), (18, 18, 22))
    d = ImageDraw.Draw(img)
    pad_l, pad_r, pad_t, pad_b = 58, 28, 36, 44
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    d.text((pad_l, 10), f"FRAME-TO-FRAME MOTION DELTA (threshold={threshold:.1f})", font=_load_font(15), fill=(230, 230, 235))
    max_d = max(max(deltas, default=1.0) * 1.15, threshold * 1.25, 10.0)
    # Planned cut bands
    dur = len(deltas) / max(1.0, fps)
    for c in planned_cuts:
        cx = pad_l + int((c / max(0.01, dur)) * pw)
        d.rectangle([cx - 8, pad_t, cx + 8, pad_t + ph], fill=(52, 54, 72))
    # Threshold line
    ty = pad_t + ph - int((threshold / max_d) * ph)
    d.line([(pad_l, ty), (pad_l + pw, ty)], fill=(215, 90, 70), width=1)
    # Curve
    if len(deltas) >= 2:
        pts = []
        for i, val in enumerate(deltas):
            x = pad_l + int((i / (len(deltas) - 1)) * pw)
            y = pad_t + ph - int((val / max_d) * ph)
            pts.append((x, y))
        d.line(pts, fill=(130, 220, 140), width=2)
    # Axes & ticks
    d.line([(pad_l, pad_t), (pad_l, pad_t + ph), (pad_l + pw, pad_t + ph)], fill=(120, 120, 130), width=2)
    font = _load_font(13)
    for s in range(int(dur) + 1):
        tx = pad_l + int((s / max(0.01, dur)) * pw)
        d.text((tx - 8, pad_t + ph + 8), f"{s}s", font=font, fill=(180, 180, 190))
    d.text((8, ty - 8), f"{threshold:.0f}", font=font, fill=(215, 110, 90))
    img.save(out_path)


def save_strip(frames_with_ts: list[tuple[np.ndarray, str]], out_path: Path, cols: int, thumb_w: int = 270) -> None:
    if not frames_with_ts:
        return
    h0, w0 = frames_with_ts[0][0].shape[:2]
    thumb_h = int(round(h0 * (thumb_w / w0)))
    rows = (len(frames_with_ts) + cols - 1) // cols
    gap = 8
    sheet = Image.new("RGB", (cols * thumb_w + (cols + 1) * gap, rows * (thumb_h + 26) + (rows + 1) * gap), (16, 16, 18))
    d = ImageDraw.Draw(sheet)
    font = _load_font(15)
    for i, (rgb, label) in enumerate(frames_with_ts):
        r, c = divmod(i, cols)
        x = gap + c * (thumb_w + gap)
        y = gap + r * (thumb_h + 26 + gap)
        im = Image.fromarray(rgb).resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y))
        d.text((x + 6, y + thumb_h + 4), label, font=font, fill=(235, 232, 224))
    sheet.save(out_path, quality=90)


def run_qc(video_path: Path, out_dir: Path, planned_cuts: list[float], target_lufs: float = -14.0, spike_thresh: float = 28.0) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    meta = probe_media(video_path)
    loud = measure_loudness(video_path) if meta["audio"] else {}

    cap = cv2.VideoCapture(str(video_path))
    fps = cap.get(cv2.CAP_PROP_FPS) or (meta["video"]["fps"] if meta["video"] else 30.0)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    deltas: list[float] = []
    lums: list[float] = []
    prev_small = None
    sample_count = min(12, max(4, total_frames))
    sample_indices = set(np.linspace(0, max(0, total_frames - 1), sample_count).astype(int).tolist())
    edge_indices = set(list(range(min(4, total_frames))) + list(range(max(0, total_frames - 4), total_frames)))
    contact_frames: list[tuple[np.ndarray, str]] = []
    edge_frames: list[tuple[np.ndarray, str]] = []

    idx = 0
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        small = cv2.resize(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY), (96, 170), interpolation=cv2.INTER_AREA).astype(np.float32)
        lums.append(float(small.mean()))
        if prev_small is not None:
            deltas.append(float(np.abs(small - prev_small).mean()))
        prev_small = small
        if idx in sample_indices or idx in edge_indices:
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            lbl = f"f{idx} ({idx / fps:.2f}s)"
            if idx in sample_indices:
                contact_frames.append((rgb, lbl))
            if idx in edge_indices:
                edge_frames.append((rgb, lbl))
        idx += 1
    cap.release()

    # Detect unplanned spikes & isolated 1-frame flashes
    unplanned_spikes = []
    for i, val in enumerate(deltas):
        t_s = (i + 1) / fps
        if val > spike_thresh and not any(abs(t_s - c) <= 0.35 for c in planned_cuts):
            unplanned_spikes.append({"frame": i + 1, "time_s": round(t_s, 3), "delta": round(val, 2)})

    flashes = []
    for i in range(1, len(lums) - 1):
        nbr = 0.5 * (lums[i - 1] + lums[i + 1])
        if abs(lums[i] - nbr) > 45.0:
            t_s = i / fps
            if not any(abs(t_s - c) <= 0.25 for c in planned_cuts):
                flashes.append({"frame": i, "time_s": round(t_s, 3), "lum_jump": round(abs(lums[i] - nbr), 1)})

    save_strip(contact_frames, out_dir / "contact_sheet.jpg", cols=4)
    save_strip(edge_frames, out_dir / "start_end_strip.jpg", cols=4)
    draw_delta_graph(deltas, fps, planned_cuts, out_dir / "frame_delta_graph.png", spike_thresh)

    # Evaluate pass/warn/fail
    issues = []
    status = "PASS"
    v = meta["video"]
    a = meta["audio"]
    if not v or v["pix_fmt"] != "yuv420p":
        issues.append("FAIL: Video stream missing or pix_fmt != yuv420p")
        status = "FAIL"
    if not a:
        issues.append("WARN: No audio stream present")
        if status == "PASS":
            status = "WARN"
    else:
        drift = abs(v["duration_s"] - a["duration_s"])
        if drift > 0.25:
            issues.append(f"FAIL: A/V duration drift {drift:.2f}s exceeds 0.25s")
            status = "FAIL"
        il = loud.get("integrated_lufs")
        tp = loud.get("true_peak_dbtp")
        if il is not None and abs(il - target_lufs) > 2.0:
            issues.append(f"WARN: Integrated loudness {il:.1f} LUFS differs from target {target_lufs:.1f} LUFS")
            if status == "PASS":
                status = "WARN"
        if tp is not None and tp > -0.5:
            issues.append(f"FAIL: True peak {tp:.2f} dBTP risks clipping (> -0.5 dBTP)")
            status = "FAIL"
    if flashes:
        issues.append(f"WARN: {len(flashes)} potential unplanned 1-frame flash(es) detected")
        if status == "PASS":
            status = "WARN"
    if len(unplanned_spikes) > 3:
        issues.append(f"WARN: {len(unplanned_spikes)} unplanned frame-delta spikes above {spike_thresh}")
        if status == "PASS":
            status = "WARN"

    report = {
        "video_path": str(video_path),
        "status": status,
        "frames_checked": idx,
        "media": meta,
        "loudness": loud,
        "max_frame_delta": round(max(deltas, default=0.0), 2),
        "avg_frame_delta": round(float(np.mean(deltas)) if deltas else 0.0, 2),
        "planned_cuts_s": planned_cuts,
        "unplanned_spikes": unplanned_spikes[:20],
        "isolated_flashes": flashes[:20],
        "issues": issues,
        "artifacts": {
            "contact_sheet": str(out_dir / "contact_sheet.jpg"),
            "start_end_strip": str(out_dir / "start_end_strip.jpg"),
            "frame_delta_graph": str(out_dir / "frame_delta_graph.png"),
        },
    }
    (out_dir / "qc_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    md = [
        f"# Video QC Report — {video_path.name}",
        "",
        f"- **Status:** `{status}`",
        f"- **Frames inspected:** `{idx}` ({meta['duration_s']:.2f}s @ {fps:.2f} fps)",
        f"- **Resolution / Codec:** `{v['width']}×{v['height']}` `{v['codec']}` `{v['pix_fmt']}` ({meta['size_mb']} MB)" if v else "- **Video:** MISSING",
        f"- **Audio:** `{a['codec']}` {a['sample_rate']} Hz {a['channels']}ch" if a else "- **Audio:** NONE",
        f"- **Loudness:** `{loud.get('integrated_lufs')}` LUFS | LRA `{loud.get('lra_lu')}` LU | True Peak `{loud.get('true_peak_dbtp')}` dBTP",
        f"- **Motion delta:** avg `{report['avg_frame_delta']}` | max `{report['max_frame_delta']}` | unplanned spikes `{len(unplanned_spikes)}` | flashes `{len(flashes)}`",
        "",
        "## Issues",
        *(["- None detected."] if not issues else [f"- {x}" for x in issues]),
        "",
        "## Artifacts",
        f"- Contact sheet: `{out_dir / 'contact_sheet.jpg'}`",
        f"- Start/End strip: `{out_dir / 'start_end_strip.jpg'}`",
        f"- Frame delta graph: `{out_dir / 'frame_delta_graph.png'}`",
    ]
    (out_dir / "qc_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"QC [{status}] {video_path.name} | {idx} frames | LUFS={loud.get('integrated_lufs')} | TP={loud.get('true_peak_dbtp')} | spikes={len(unplanned_spikes)} | flashes={len(flashes)}")
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--video", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--planned-cuts", default="")
    p.add_argument("--target-lufs", type=float, default=-14.0)
    p.add_argument("--spike-thresh", type=float, default=28.0)
    args = p.parse_args()
    cuts = [float(x.strip()) for x in args.planned_cuts.split(",") if x.strip()]
    rep = run_qc(Path(args.video), Path(args.out_dir), cuts, args.target_lufs, args.spike_thresh)
    raise SystemExit(1 if rep["status"] == "FAIL" else 0)
