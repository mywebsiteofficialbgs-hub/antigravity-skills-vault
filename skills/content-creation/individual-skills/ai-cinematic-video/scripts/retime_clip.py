"""Non-linear clip speed-ramper mapping output timeline seconds -> source clip seconds with frame blending."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

import sys
_COMMON_DIR = Path(__file__).resolve().parents[2] / "professional-creative-video-production" / "scripts"
if str(_COMMON_DIR) not in sys.path:
    sys.path.insert(0, str(_COMMON_DIR))

from studio_common import FFmpegVideoWriter  # noqa: E402


def eval_curve(t: float, points: list[tuple[float, float]]) -> float:
    """Monotone piecewise smoothstep/linear interpolation on (out_t, src_t) curve."""
    pts = sorted(points, key=lambda p: p[0])
    if t <= pts[0][0]:
        return pts[0][1]
    if t >= pts[-1][0]:
        return pts[-1][1]
    for (o0, s0), (o1, s1) in zip(pts[:-1], pts[1:]):
        if o0 <= t <= o1:
            u = (t - o0) / max(1e-9, (o1 - o0))
            return s0 + u * (s1 - s0)
    return pts[-1][1]


def retime_video(
    src_path: Path,
    out_path: Path,
    curve: list[tuple[float, float]],
    out_fps: int = 60,
    width: int | None = None,
    height: int | None = None,
) -> None:
    cap = cv2.VideoCapture(str(src_path))
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open source video: {src_path}")
    src_fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    src_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    src_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    src_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    tw, th = width or src_w, height or src_h
    dur = max(p[0] for p in curve)
    total_out = max(1, int(round(dur * out_fps)))

    cache: dict[int, np.ndarray] = {}

    def get_frame(idx: int) -> np.ndarray:
        idx = max(0, min(src_frames - 1, idx))
        if idx in cache:
            return cache[idx]
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, fr = cap.read()
        if not ok:
            raise RuntimeError(f"Failed reading source frame {idx}")
        if (fr.shape[1], fr.shape[0]) != (tw, th):
            fr = cv2.resize(fr, (tw, th), interpolation=cv2.INTER_LANCZOS4)
        rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        if len(cache) > 12:
            cache.clear()
        cache[idx] = rgb
        return rgb

    with FFmpegVideoWriter(out_path, tw, th, out_fps) as writer:
        for i in range(total_out):
            out_t = i / out_fps
            src_t = eval_curve(out_t, curve)
            fpos = src_t * src_fps
            i0 = int(np.floor(fpos))
            i1 = min(src_frames - 1, i0 + 1)
            alpha = float(fpos - i0)
            a = get_frame(i0)
            if alpha < 0.02 or i0 == i1:
                writer.write(a)
            else:
                b = get_frame(i1)
                blend = cv2.addWeighted(a, 1.0 - alpha, b, alpha, 0.0)
                writer.write(blend)
    cap.release()
    print(f"Retimed {src_path.name} -> {out_path.name} ({total_out} frames @ {out_fps} fps)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--src", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--curve", required=True, help='JSON list of [out_s, src_s], e.g. "[[0,0],[1,0.4],[2,2.8],[3,4.0]]"')
    p.add_argument("--fps", type=int, default=60)
    p.add_argument("--width", type=int, default=None)
    p.add_argument("--height", type=int, default=None)
    args = p.parse_args()
    pts = [(float(a), float(b)) for a, b in json.loads(args.curve)]
    retime_video(Path(args.src), Path(args.out), pts, args.fps, args.width, args.height)
