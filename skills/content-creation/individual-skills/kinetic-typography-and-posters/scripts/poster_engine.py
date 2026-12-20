"""Reusable kinetic typography & editorial poster engine (Pillow + NumPy + OpenCV)."""
from __future__ import annotations

import math
from pathlib import Path
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

_COMMON_DIR = Path(__file__).resolve().parents[2] / "professional-creative-video-production" / "scripts"
if str(_COMMON_DIR) not in sys.path:
    sys.path.insert(0, str(_COMMON_DIR))

from studio_common import clamp, ease_out_cubic, ease_out_expo, load_font, wrap_text  # noqa: E402


def draw_corner_brackets(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    color: tuple[int, int, int],
    arm: int = 38,
    width: int = 6,
    progress: float = 1.0,
) -> None:
    x0, y0, x1, y1 = box
    a = int(arm * clamp(progress))
    if a <= 2:
        return
    # TL, TR, BL, BR
    draw.line([(x0, y0 + a), (x0, y0), (x0 + a, y0)], fill=color, width=width)
    draw.line([(x1 - a, y0), (x1, y0), (x1, y0 + a)], fill=color, width=width)
    draw.line([(x0, y1 - a), (x0, y1), (x0 + a, y1)], fill=color, width=width)
    draw.line([(x1 - a, y1), (x1, y1), (x1, y1 - a)], fill=color, width=width)


def paste_blur_to_sharp_text(
    canvas: Image.Image,
    text: str,
    xy: tuple[int, int],
    font_name: str,
    size: int,
    color: tuple[int, int, int],
    progress: float,
    anchor: str = "mm",
    max_blur: float = 12.0,
    rise_px: int = 28,
) -> tuple[int, int, int, int]:
    """Render text sharpening out of blur with gentle rise and alpha fade."""
    p = ease_out_expo(clamp(progress))
    if p <= 0.01:
        return (xy[0], xy[1], xy[0], xy[1])
    font = load_font(font_name, size)
    pad = int(max_blur * 3) + 20
    tmp_draw = ImageDraw.Draw(canvas)
    bbox = tmp_draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    layer = Image.new("RGBA", (tw + pad * 2, th + pad * 2), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((pad - bbox[0], pad - bbox[1]), text, font=font, fill=(*color, int(255 * clamp(p * 1.25))))
    sigma = max_blur * (1.0 - p)
    if sigma > 0.35:
        layer = layer.filter(ImageFilter.GaussianBlur(radius=sigma))
    ox, oy = xy
    if anchor == "mm":
        px, py = ox - layer.width // 2, oy - layer.height // 2
    elif anchor == "lm":
        px, py = ox - pad, oy - layer.height // 2
    else:
        px, py = ox - pad, oy - pad
    py += int(rise_px * (1.0 - p))
    canvas.paste(layer, (px, py), layer)
    return (px + pad, py + pad, px + pad + tw, py + pad + th)


def draw_orbital_arc_text(
    canvas: Image.Image,
    text: str,
    center: tuple[float, float],
    radius: float,
    start_deg: float,
    span_deg: float,
    font_name: str,
    size: int,
    color: tuple[int, int, int],
    progress: float = 1.0,
) -> None:
    """Place rotated glyphs individually along a circular arc around a subject."""
    font = load_font(font_name, size)
    n = len(text)
    if n == 0:
        return
    p = ease_out_cubic(clamp(progress))
    shown_n = max(0, int(math.ceil(n * p)))
    for i in range(shown_n):
        ch = text[i]
        u = i / max(1, n - 1) if n > 1 else 0.5
        ang_deg = start_deg + u * span_deg
        ang = math.radians(ang_deg)
        gx = center[0] + radius * math.cos(ang)
        gy = center[1] + radius * math.sin(ang)
        glyph_img = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glyph_img)
        char_p = clamp((p - i * (0.5 / max(1, n))) * 2.2)
        gd.text((size, size), ch, font=font, fill=(*color, int(255 * char_p)), anchor="mm")
        rot = glyph_img.rotate(-(ang_deg + 90), resample=Image.Resampling.BICUBIC)
        canvas.paste(rot, (int(gx - rot.width / 2), int(gy - rot.height / 2)), rot)


def apply_glint_sweep(
    canvas_rgb: np.ndarray,
    box: tuple[int, int, int, int],
    progress: float,
    color: tuple[int, int, int] = (255, 245, 220),
    width_px: int = 90,
) -> np.ndarray:
    """Diagonal specular glint passing across a headline or badge."""
    if progress <= 0.0 or progress >= 1.0:
        return canvas_rgb
    x0, y0, x1, y1 = box
    out = canvas_rgb.astype(np.float32)
    roi_h, roi_w = max(1, y1 - y0), max(1, x1 - x0)
    yy, xx = np.mgrid[0:roi_h, 0:roi_w].astype(np.float32)
    cx = (roi_w + width_px * 2) * progress - width_px
    diag = (xx - cx) + (yy - roi_h * 0.5) * 0.35
    band = np.exp(-(diag * diag) / (2.0 * (width_px * 0.35) ** 2))
    band = band[..., None]
    tint = np.array(color, dtype=np.float32).reshape(1, 1, 3)
    out[y0:y1, x0:x1] = np.clip(out[y0:y1, x0:x1] + band * tint * 0.42, 0, 255)
    return out.astype(np.uint8)


def build_newspaper_front_page(
    width: int = 920,
    height: int = 1180,
    masthead: str = "THE CIVIC LEDGER",
    date_line: str = "VOL. IV · ARCHIVE EDITION",
    headline: str = "EVIDENCE OVER NOISE",
    subhead: str = "From primary records to plain language, verified line by line.",
    highlight_phrase: str = "primary records",
    highlight_progress: float = 0.0,
    paper_rgb: tuple[int, int, int] = (236, 228, 210),
    ink_rgb: tuple[int, int, int] = (24, 21, 19),
    accent_rgb: tuple[int, int, int] = (218, 200, 72),
    inset_image: Image.Image | None = None,
) -> Image.Image:
    """Create an original editorial newspaper front page with highlighter swipe & crisp typography."""
    img = Image.new("RGB", (width, height), paper_rgb)
    d = ImageDraw.Draw(img)
    pad = 54
    d.line([(pad, 52), (width - pad, 52)], fill=ink_rgb, width=4)
    f_meta = load_font("consola.ttf", 22)
    mw = d.textlength(date_line, font=f_meta)
    d.text(((width - mw) / 2, 64), date_line, font=f_meta, fill=(92, 84, 72))
    d.line([(pad, 98), (width - pad, 98)], fill=ink_rgb, width=2)

    max_mast_w = width - pad * 2
    mast_size = 72
    f_mast = load_font("georgiab.ttf", mast_size)
    while d.textlength(masthead, font=f_mast) > max_mast_w and mast_size > 28:
        mast_size -= 2
        f_mast = load_font("georgiab.ttf", mast_size)
    tw = d.textlength(masthead, font=f_mast)
    d.text(((width - tw) / 2, 118 + (72 - mast_size) // 2), masthead, font=f_mast, fill=ink_rgb)
    d.line([(pad, 216), (width - pad, 216)], fill=ink_rgb, width=6)
    d.line([(pad, 226), (width - pad, 226)], fill=ink_rgb, width=2)

    # Headline
    f_head = load_font("georgiab.ttf", 84)
    hlines = wrap_text(d, headline, f_head, width - pad * 2)
    y = 258
    for ln in hlines:
        lw = d.textlength(ln, font=f_head)
        d.text(((width - lw) / 2, y), ln, font=f_head, fill=ink_rgb)
        y += 96

    # Subhead with animated highlighter swipe BEHIND dark text
    y += 16
    f_sub = load_font("georgiai.ttf", 36)
    slines = wrap_text(d, subhead, f_sub, width - pad * 2 - 20)
    hp = ease_out_cubic(clamp(highlight_progress))
    if hp > 0.01 and highlight_phrase:
        for li, ln in enumerate(slines):
            idx = ln.lower().find(highlight_phrase.lower())
            if idx >= 0:
                lw_full = d.textlength(ln, font=f_sub)
                start_x = (width - lw_full) / 2
                pre = ln[:idx]
                hit = ln[idx : idx + len(highlight_phrase)]
                hx0 = start_x + d.textlength(pre, font=f_sub) - 6
                hw = (d.textlength(hit, font=f_sub) + 12) * hp
                hy = y + li * 48
                d.rectangle([hx0, hy + 2, hx0 + hw, hy + 42], fill=accent_rgb)
    for ln in slines:
        lw = d.textlength(ln, font=f_sub)
        d.text(((width - lw) / 2, y), ln, font=f_sub, fill=ink_rgb)
        y += 48

    y += 28
    d.line([(pad, y), (width - pad, y)], fill=ink_rgb, width=2)
    y += 26

    # 3-column body texture + optional inset halftone photo
    col_gap = 28
    col_w = (width - pad * 2 - col_gap * 2) // 3
    if inset_image is not None:
        iw = col_w * 2 + col_gap
        ih = min(380, height - y - 120)
        fit = inset_image.convert("RGB").resize((iw, ih), Image.Resampling.LANCZOS)
        img.paste(fit, (pad, y))
        d.rectangle([pad, y, pad + iw, y + ih], outline=ink_rgb, width=2)
        # Column 3 beside inset
        cx = pad + (col_w + col_gap) * 2
        for ry in range(y + 10, y + ih - 10, 22):
            line_len = col_w - (40 if (ry // 22) % 5 == 4 else 0)
            d.rectangle([cx, ry, cx + line_len, ry + 8], fill=(108, 98, 86))
        y += ih + 30

    for c_idx in range(3):
        cx = pad + c_idx * (col_w + col_gap)
        for ry in range(y, height - 64, 24):
            line_len = col_w - (36 if (ry // 24 + c_idx) % 4 == 3 else 0)
            d.rectangle([cx, ry, cx + line_len, ry + 8], fill=(120, 110, 96))
        if c_idx < 2:
            d.line([(cx + col_w + col_gap // 2, y), (cx + col_w + col_gap // 2, height - 64)], fill=(175, 165, 148), width=1)

    d.rectangle([16, 16, width - 16, height - 16], outline=ink_rgb, width=2)
    return img


if __name__ == "__main__":
    page = build_newspaper_front_page(highlight_progress=0.85)
    assert page.size == (920, 1180)
    print("poster_engine self-check PASSED", page.size)
