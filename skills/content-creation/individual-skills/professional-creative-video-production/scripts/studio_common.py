"""Shared utilities for professional-creative-video-production.

Provides:
- Easing curves (smooth analytic curves — never jittery raw tables)
- OKLab perceptual hue-switch recolorer (preserves lightness, shadows & skin tones)
- Hex/RGB color helpers & WCAG contrast foreground selector
- Streaming FFmpeg pipe writer (RAM-safe for 4 GB systems!)
- Word-timestamp JSON loader & safe text wrapping helpers
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FFMPEG_BIN = r"S:\ffmpeg\bin\ffmpeg.exe" if Path(r"S:\ffmpeg\bin\ffmpeg.exe").exists() else "ffmpeg"
FFPROBE_BIN = r"S:\ffmpeg\bin\ffprobe.exe" if Path(r"S:\ffmpeg\bin\ffprobe.exe").exists() else "ffprobe"
WIN_FONTS = Path(r"C:\Windows\Fonts")


# ---------------------------------------------------------------------------
# Easing curves (0..1 -> 0..1)
# ---------------------------------------------------------------------------
def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if x < lo else (hi if x > hi else x)


def smoothstep(t: float) -> float:
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)


def ease_out_cubic(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def ease_out_quint(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 5


def ease_out_expo(t: float) -> float:
    t = clamp(t)
    return 1.0 if t >= 1.0 else 1.0 - 2.0 ** (-10.0 * t)


def ease_in_out_cubic(t: float) -> float:
    t = clamp(t)
    return 4.0 * t * t * t if t < 0.5 else 1.0 - ((-2.0 * t + 2.0) ** 3) / 2.0


def ease_out_back(t: float, s: float = 1.35) -> float:
    t = clamp(t)
    return 1.0 + (s + 1.0) * (t - 1.0) ** 3 + s * (t - 1.0) ** 2


def seg_progress(t: float, start: float, end: float, ease=ease_out_cubic) -> float:
    if end <= start:
        return 1.0 if t >= end else 0.0
    return ease(clamp((t - start) / (end - start)))


# ---------------------------------------------------------------------------
# Color & OKLab perceptual hue-switch
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(rgb: Sequence[int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def _srgb_to_linear(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _linear_to_srgb(c: np.ndarray) -> np.ndarray:
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * (c ** (1.0 / 2.4)) - 0.055)


def rgb_to_oklab(rgb: np.ndarray) -> np.ndarray:
    """Convert float RGB in [0,1] (...,3) to OKLab (L,a,b)."""
    lin = _srgb_to_linear(np.clip(rgb, 0.0, 1.0))
    r, g, b = lin[..., 0], lin[..., 1], lin[..., 2]
    l = np.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    m = np.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    s = np.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b_ = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return np.stack([L, a, b_], axis=-1)


def oklab_to_rgb(lab: np.ndarray) -> np.ndarray:
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = +4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_
    g = -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_
    b_ = -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_
    return np.clip(_linear_to_srgb(np.stack([r, g, b_], axis=-1)), 0.0, 1.0)


def oklab_hue_switch(
    img_rgb_u8: np.ndarray,
    src_hue_range_deg: tuple[float, float] = (170.0, 305.0),
    target_hue_deg: float = 48.0,
    min_chroma: float = 0.04,
) -> np.ndarray:
    """Remap chromatic pixels in src_hue_range_deg to target_hue_deg preserving OKLab lightness.

    Leaves greys, whites, blacks, and skin tones untouched.
    """
    arr = img_rgb_u8.astype(np.float32) / 255.0
    lab = rgb_to_oklab(arr)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    chroma = np.sqrt(a * a + b * b)
    hue_deg = (np.degrees(np.arctan2(b, a)) + 360.0) % 360.0
    lo, hi = src_hue_range_deg
    if lo <= hi:
        in_hue = (hue_deg >= lo) & (hue_deg <= hi)
    else:
        in_hue = (hue_deg >= lo) | (hue_deg <= hi)
    # Soft feather near hue boundary (12 deg)
    dist = np.minimum(np.abs(hue_deg - lo), np.abs(hue_deg - hi))
    mask = in_hue & (chroma > min_chroma)
    rad = math.radians(target_hue_deg)
    new_a = np.where(mask, chroma * math.cos(rad), a)
    new_b = np.where(mask, chroma * math.sin(rad), b)
    out = oklab_to_rgb(np.stack([L, new_a, new_b], axis=-1))
    return (out * 255.0 + 0.5).astype(np.uint8)


def relative_luminance(rgb: Sequence[int]) -> float:
    vals = [c / 255.0 for c in rgb]
    lin = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in vals]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def pick_readable_text_color(bg_rgb: Sequence[int], dark=(18, 16, 18), light=(248, 246, 242)):
    return dark if relative_luminance(bg_rgb) > 0.38 else light


# ---------------------------------------------------------------------------
# Font & text helpers
# ---------------------------------------------------------------------------
def load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    candidates = [
        Path(name),
        WIN_FONTS / name,
        WIN_FONTS / f"{name}.ttf",
        WIN_FONTS / "arialbd.ttf",
        WIN_FONTS / "arial.ttf",
    ]
    for p in candidates:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= max_width or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------------------
# Streaming FFmpeg video writer (low RAM footprint)
# ---------------------------------------------------------------------------
class FFmpegVideoWriter:
    """Streams raw RGB24 frames directly to FFmpeg H.264 MP4 without buffering video in RAM."""

    def __init__(
        self,
        output_path: str | Path,
        width: int = 1080,
        height: int = 1920,
        fps: int = 60,
        crf: int = 18,
        preset: str = "medium",
        audio_path: str | Path | None = None,
    ):
        self.output_path = Path(output_path)
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        self.width = width
        self.height = height
        cmd = [
            FFMPEG_BIN, "-y",
            "-f", "rawvideo",
            "-vcodec", "rawvideo",
            "-pix_fmt", "rgb24",
            "-s", f"{width}x{height}",
            "-r", str(fps),
            "-i", "-",
        ]
        if audio_path is not None and Path(audio_path).exists():
            cmd += ["-i", str(audio_path), "-shortest"]
        cmd += [
            "-c:v", "libx264",
            "-preset", preset,
            "-crf", str(crf),
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
        ]
        if audio_path is not None and Path(audio_path).exists():
            cmd += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
        cmd.append(str(self.output_path))
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        self.frame_count = 0

    def write(self, frame: Image.Image | np.ndarray) -> None:
        if isinstance(frame, Image.Image):
            if frame.mode != "RGB":
                frame = frame.convert("RGB")
            if frame.size != (self.width, self.height):
                frame = frame.resize((self.width, self.height), Image.Resampling.LANCZOS)
            buf = frame.tobytes()
        else:
            if frame.shape[0] != self.height or frame.shape[1] != self.width:
                raise ValueError(f"Expected {self.height}x{self.width}, got {frame.shape[:2]}")
            buf = np.ascontiguousarray(frame[..., :3], dtype=np.uint8).tobytes()
        assert self.proc.stdin is not None
        self.proc.stdin.write(buf)
        self.frame_count += 1

    def close(self) -> None:
        if self.proc.stdin:
            self.proc.stdin.close()
        stderr = self.proc.stderr.read().decode("utf-8", errors="replace") if self.proc.stderr else ""
        rc = self.proc.wait()
        if rc != 0:
            raise RuntimeError(f"FFmpeg encode failed (rc={rc}):\n{stderr[-1500:]}")

    def __enter__(self) -> "FFmpegVideoWriter":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        if exc_type is None:
            self.close()
        else:
            if self.proc.stdin:
                self.proc.stdin.close()
            self.proc.kill()
            self.proc.wait()


def load_words_json(path: str | Path) -> list[dict]:
    """Load word timing entries: [{'word': str, 'start': float, 'end': float}, ...]."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["words"] if isinstance(data, dict) and "words" in data else data


if __name__ == "__main__":
    # Self-check: easing bounds + OKLab roundtrip + hue switch preserves lightness & grey
    assert abs(ease_out_expo(0.0)) < 1e-6 and abs(ease_out_expo(1.0) - 1.0) < 1e-6
    sample = np.array([[[40, 110, 235], [180, 180, 180], [210, 165, 130]]], dtype=np.uint8)
    switched = oklab_hue_switch(sample, src_hue_range_deg=(200, 290), target_hue_deg=48)
    assert np.allclose(switched[0, 1], [180, 180, 180], atol=2), f"Grey shifted: {switched[0, 1]}"
    assert np.allclose(switched[0, 2], [210, 165, 130], atol=2), f"Skin tone shifted: {switched[0, 2]}"
    assert switched[0, 0, 0] > switched[0, 0, 2], f"Blue did not shift warm: {switched[0, 0]}"
    assert pick_readable_text_color((245, 240, 230))[0] < 50
    assert pick_readable_text_color((20, 20, 24))[0] > 200
    print("studio_common self-check PASSED", switched[0, 0].tolist())
