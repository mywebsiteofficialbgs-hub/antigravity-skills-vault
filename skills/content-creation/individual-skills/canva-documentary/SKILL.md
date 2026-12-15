---
name: canva-documentary
description: Create, iterate, and export documentary visuals in Canva (title cards, date cards, evidence/fact cards, maps, lower thirds, and thumbnails) using Canva MCP tools. Adapts to the user's evolving style and branding per episode.
---

# Documentary Graphics Workflow (Canva MCP)

Use the connected Canva MCP tools to build broadcast-quality documentary visuals while staying flexible to the user's latest creative direction.

## 1. Adaptive Visual Direction (No Rigid Presets)
- **Follow the current prompt first:** Always prioritize the colors, fonts, mood, and layout upgrades the user specifies in the current chat or references from an existing design/brand kit.
- **Check for Brand Kits or Templates:** If the user mentions using their latest branding or templates, call `list-brand-kits` or `search-brand-templates` first before generating from scratch.
- **Keep it broadcast-ready:** Default to clean 16:9 (`1920x1080`) framing, strong visual hierarchy, uncluttered typography, and high readability on mobile and desktop screens.
- **Transparent / Overlay Assets:** When creating lower thirds, badges, or overlays for external video editors, place them on a clean solid-color (e.g., green screen) background if transparent PNG export isn't available.
- **LOKKHOJ Media Article / News Report Cards (MANDATORY):** Whenever designing a media article, news report, or newspaper clipping for a LOKKHOJ video, strictly follow [`media-article-presentation-rule.md`](file:///C:/Users/Harsh%20Singh/.gemini/config/skills/lokkhoj-intelligence/references/media-article-presentation-rule.md) (Publication Name → Exact Original Headline in black serif → Exact Date/Time with IST → Article Image & Excerpt with yellow highlighter strokes, warm cream panel, subject-matched darkened/blurred background, saffron & green LOKKHOJ accents, and English-only on-screen text).

## 2. Canva MCP Execution Workflow
1. **Clarify only if needed:** If the visual style for a new episode isn't specified, briefly ask for the mood/color direction—or offer to match an existing Canva design.
2. **Generate in small batches:** Use `generate-design` with clear layout and tone details. Keep slide decks to 1–5 slides per call for fast, reliable generation.
3. **Preview before saving:** Always display generated candidates and ask which one the user prefers before calling `create-design-from-candidate`.
4. **Safe edits:** When updating existing designs, use `start-editing-transaction` → `perform-editing-operations`, show the preview, and wait for user approval before calling `commit-editing-transaction`.
5. **Clean exports:** Check `get-export-formats` first, then export as high-res `png` (static graphics) or `mp4` (animated slides) and always share the download URL.
