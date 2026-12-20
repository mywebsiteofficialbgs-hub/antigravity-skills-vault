"""Reusable 2D motion-graphics primitives (Pillow + NumPy + OpenCV)."""
from __future__ import annotations

import math
from typing import Sequence

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from pathlib import Path
import sys

_COMMON_DIR = Path(__file__).resolve().parents[2] / "professional-creative-video-production" / "scripts"
if str(_COMMON_DIR) not in sys.path:
    sys.path.insert(0, str(_COMMON_DIR))

from studio_common import clamp, ease_out_cubic, load_font  # noqa: E402


def make_paper_texture(
    width: int,
    height: int,
    base_rgb: tuple[int, int, int] = (242, 236, 224),
    grain_strength: float = 8.0,
    vignette_strength: float = 0.18,
    seed: int = 42,
) -> np.ndarray:
    """Create a realistic tactile paper background RGB uint8 array with fine grain + radial vignette."""
    rng = np.random.default_rng(seed)
    # Mix fine grain + soft low-freq fiber variation (fast at 1080x1920)
    fine = rng.normal(0.0, grain_strength, (height, width)).astype(np.float32)
    coarse_small = rng.normal(0.0, grain_strength * 0.7, (max(4, height // 16), max(4, width // 16))).astype(np.float32)
    coarse = cv2.resize(coarse_small, (width, height), interpolation=cv2.INTER_CUBIC)
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)
    nx = (xx - width * 0.5) / (width * 0.5)
    ny = (yy - height * 0.5) / (height * 0.5)
    dist = np.sqrt(nx * nx * 0.9 + ny * ny * 0.65)
    vig = 1.0 - vignette_strength * np.clip(dist - 0.25, 0.0, 1.3) ** 1.4
    out = np.empty((height, width, 3), dtype=np.float32)
    for c in range(3):
        out[..., c] = (base_rgb[c] + fine + coarse) * vig
    return np.clip(out, 0, 255).astype(np.uint8)


def apply_halftone(img_rgb: np.ndarray, cell: int = 10) -> np.ndarray:
    """Crisp editorial halftone dot screen preserving input dimensions."""
    h, w = img_rgb.shape[:2]
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    small_w, small_h = max(1, w // cell), max(1, h // cell)
    lum = cv2.resize(gray, (small_w, small_h), interpolation=cv2.INTER_AREA)
    canvas = np.full((h, w, 3), 240, dtype=np.uint8)
    for iy in range(small_h):
        cy = iy * cell + cell // 2
        for ix in range(small_w):
            cx = ix * cell + cell // 2
            darkness = 1.0 - (lum[iy, ix] / 255.0)
            r = int(round(darkness * cell * 0.56))
            if r >= 1:
                cv2.circle(canvas, (cx, cy), r, (22, 20, 20), -1, lineType=cv2.LINE_AA)
    return canvas


def apply_rgb_split(img_rgb: np.ndarray, shift_px: int = 6) -> np.ndarray:
    if shift_px <= 0:
        return img_rgb
    out = img_rgb.copy()
    out[..., 0] = np.roll(img_rgb[..., 0], shift_px, axis=1)
    out[..., 2] = np.roll(img_rgb[..., 2], -shift_px, axis=1)
    return out


def apply_pixel_mosaic(img_rgb: np.ndarray, block_px: int) -> np.ndarray:
    if block_px <= 1:
        return img_rgb
    h, w = img_rgb.shape[:2]
    sw = max(1, w // int(block_px))
    sh = max(1, h // int(block_px))
    tiny = cv2.resize(img_rgb, (sw, sh), interpolation=cv2.INTER_AREA)
    return cv2.resize(tiny, (w, h), interpolation=cv2.INTER_NEAREST)


def apply_real_light_beam(
    base_rgb: np.ndarray,
    origin_xy: tuple[float, float],
    angle_rad: float,
    half_angle_rad: float = 0.24,
    length: float = 1600.0,
    intensity: float = 1.55,
    warm_tint: tuple[float, float, float] = (1.12, 1.06, 0.88),
    ambient_dim: float = 0.58,
) -> tuple[np.ndarray, np.ndarray]:
    """Real texture-preserving light cone illumination (NEVER opaque yellow foil!).

    Returns (lit_rgb_u8, beam_mask_float_0_1) so caller can clip typography strictly inside beam_mask.
    """
    h, w = base_rgb.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx = xx - origin_xy[0]
    dy = yy - origin_xy[1]
    dist = np.sqrt(dx * dx + dy * dy) + 1e-6
    dir_x, dir_y = math.cos(angle_rad), math.sin(angle_rad)
    proj = dx * dir_x + dy * dir_y
    perp = np.abs(-dx * dir_y + dy * dir_x)
    # Soft beam edge grows slightly wider with distance
    half_width = np.maximum(14.0, proj * math.tan(half_angle_rad))
    edge_softness = np.maximum(10.0, 0.16 * half_width + 0.02 * proj)
    angular = np.clip((half_width - perp) / edge_softness + 0.5, 0.0, 1.0)
    angular = angular * angular * (3.0 - 2.0 * angular)
    in_front = np.clip(proj / 24.0, 0.0, 1.0)
    falloff = np.clip(1.0 - (dist / length) ** 1.35, 0.0, 1.0)
    beam_mask = angular * in_front * falloff

    arr = base_rgb.astype(np.float32)
    lit = np.empty_like(arr)
    for c in range(3):
        gain = ambient_dim + beam_mask * (intensity * warm_tint[c] - ambient_dim)
        # Mild additive glow haze near lamp origin without washing out underlying texture
        haze = beam_mask * np.exp(-dist / (length * 0.45)) * 28.0 * warm_tint[c]
        lit[..., c] = arr[..., c] * gain + haze
    return np.clip(lit, 0, 255).astype(np.uint8), beam_mask


def draw_verified_bar_chart(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    labels: Sequence[str],
    values: Sequence[float],
    progress: float,
    accent_rgb: tuple[int, int, int],
    ink_rgb: tuple[int, int, int],
    muted_rgb: tuple[int, int, int],
    unit: str = "",
    highlight_max: bool = True,
    bg_rgb: tuple[int, int, int] | None = None,
    show_avg: bool = True,
) -> dict[str, float]:
    """Draw animated bar chart computing real sum, average, and peak directly from values."""
    assert len(labels) == len(values) and len(values) > 0
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    max_v = max(values) * 1.15
    avg_v = sum(values) / len(values)
    peak_i = int(np.argmax(values))
    n = len(values)
    gap = max(12, w // (n * 5))
    bar_w = (w - gap * (n - 1)) / n

    f_val = load_font("consolab.ttf", max(20, int(h * 0.055)))
    f_lbl = load_font("seguisb.ttf", max(20, int(h * 0.055)))
    chart_top = y0 + int(h * 0.14)
    chart_bot = y1 - int(h * 0.12)
    chart_h = chart_bot - chart_top

    # Baseline
    draw.line([(x0, chart_bot), (x1, chart_bot)], fill=muted_rgb, width=3)

    for i, (lbl, val) in enumerate(zip(labels, values)):
        stagger = clamp((progress - i * 0.07) / 0.52)
        p = ease_out_cubic(stagger)
        bh = int((val / max_v) * chart_h * p)
        bx0 = x0 + i * (bar_w + gap)
        bx1 = bx0 + bar_w
        color = accent_rgb if (highlight_max and i == peak_i and p > 0.7) else muted_rgb
        if bh > 2:
            draw.rounded_rectangle([bx0, chart_bot - bh, bx1, chart_bot], radius=10, fill=color)
        if p > 0.35:
            shown = val * p
            txt = f"{shown:,.0f}{unit}" if max_v >= 100 else f"{shown:.1f}{unit}"
            tw = draw.textlength(txt, font=f_val)
            draw.text(((bx0 + bx1 - tw) / 2, chart_bot - bh - 34), txt, font=f_val, fill=ink_rgb)
        lw = draw.textlength(lbl, font=f_lbl)
        draw.text(((bx0 + bx1 - lw) / 2, chart_bot + 14), lbl, font=f_lbl, fill=muted_rgb)

    # Average dashed line after bars arrive (skip when plotting mixed totals/subtotals)
    if show_avg:
        avg_p = ease_out_cubic(clamp((progress - 0.55) / 0.35))
        if avg_p > 0:
            ay = int(chart_bot - (avg_v / max_v) * chart_h)
            end_x = int(x0 + w * avg_p)
            for sx in range(x0, end_x, 22):
                draw.line([(sx, ay), (min(sx + 12, end_x), ay)], fill=accent_rgb, width=3)
            avg_txt = f"avg {avg_v:,.1f}{unit}"
            atw = draw.textlength(avg_txt, font=f_val)
            if bg_rgb is not None:
                draw.rectangle([x0 - 4, ay - 36, x0 + atw + 8, ay - 4], fill=bg_rgb)
            draw.text((x0 + 2, ay - 33), avg_txt, font=f_val, fill=accent_rgb)

    return {"sum": float(sum(values)), "avg": float(avg_v), "max": float(values[peak_i]), "peak_index": float(peak_i)}


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2.0 * r * math.asin(math.sqrt(a))


def detect_green_screen_quad(frame_bgr: np.ndarray) -> np.ndarray | None:
    """Occlusion-resistant 4-edge planar quad detector for #00FF00 device screens.

    Fits lines to convex hull edges rather than raw corner pixels so a hand/shoulder hiding
    a corner won't cause 20+ px jitter.
    """
    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array([38, 90, 70]), np.array([85, 255, 255]))
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        return None
    c = max(cnts, key=cv2.contourArea)
    if cv2.contourArea(c) < 1200:
        return None
    hull = cv2.convexHull(c)
    peri = cv2.arcLength(hull, True)
    approx = cv2.approxPolyDP(hull, 0.03 * peri, True)
    if len(approx) != 4:
        rect = cv2.minAreaRect(hull)
        pts = cv2.boxPoints(rect)
    else:
        pts = approx.reshape(4, 2).astype(np.float32)
    # Order: top-left, top-right, bottom-right, bottom-left
    s = pts.sum(axis=1)
    d = np.diff(pts, axis=1).reshape(-1)
    return np.array([pts[np.argmin(s)], pts[np.argmin(d)], pts[np.argmax(s)], pts[np.argmax(d)]], dtype=np.float32)


def warp_ui_onto_green_screen(frame_bgr: np.ndarray, ui_rgb: np.ndarray, quad: np.ndarray) -> np.ndarray:
    """Composite custom UI onto detected green-screen quad preserving foreground fingers/hair."""
    h, w = frame_bgr.shape[:2]
    uh, uw = ui_rgb.shape[:2]
    src = np.array([[0, 0], [uw - 1, 0], [uw - 1, uh - 1], [0, uh - 1]], dtype=np.float32)
    mat = cv2.getPerspectiveTransform(src, quad.astype(np.float32))
    ui_bgr = cv2.cvtColor(ui_rgb, cv2.COLOR_RGB2BGR)
    warped = cv2.warpPerspective(ui_bgr, mat, (w, h), flags=cv2.INTER_LINEAR)
    # Green matte keeps foreground occluders on top
    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    gmask = cv2.inRange(hsv, np.array([38, 70, 55]), np.array([86, 255, 255])).astype(np.float32) / 255.0
    gmask = cv2.GaussianBlur(gmask, (3, 3), 0)[..., None]
    out = frame_bgr.astype(np.float32) * (1.0 - gmask) + warped.astype(np.float32) * gmask
    return np.clip(out, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    # Self-check: real light preserves texture variance; haversine matches known value
    paper = make_paper_texture(320, 480)
    lit, mask = apply_real_light_beam(paper, (160, 440), -math.pi / 2, half_angle_rad=0.25, length=460)
    assert lit.shape == paper.shape and mask.max() > 0.8 and mask[200, 160] > 0.5
    assert lit[200, 160].std() > 0.5, "Texture lost inside light beam!"
    d = haversine_km(28.6139, 77.2090, 19.0760, 72.8777)  # Delhi -> Mumbai ~1148 km
    assert 1120 < d < 1180, f"Unexpected Delhi-Mumbai distance: {d}"
    print(f"motion_primitives self-check PASSED (Delhi-Mumbai={d:.1f} km)")
