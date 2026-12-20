# DaVinci Resolve & MCP Integration Assessment

Verified research date: **2026-12-20**.

---

## 1. Local Installation Status (Verified)

- **DaVinci Resolve installed on this machine?** **No.** Checked `C:\Program Files\Blackmagic Design`, `D:\`, and `S:\` — no DaVinci Resolve installation found.
- **No MCP server installed or fabricated.** Per studio policy, we do not invent packages or claim unverified installations.

---

## 2. DaVinci Resolve MCP Availability Research

1. **Official Blackmagic Design MCP server:** **Does not exist** as a first-party GitHub repository. Blackmagic provides the official Python/Lua Scripting API (`DaVinciResolveScript` / `fusionscript.dll` on Windows). Note: newer DaVinci Resolve Studio builds (21.1+) have started exposing built-in AI assistant setup menus (`File > Setup AI Assistants`).
2. **Community Open-Source MCP Servers:**
   - **`samuelgursky/davinci-resolve-mcp`** — Broad coverage of Media Pool, Timeline, Color, Fusion, Fairlight, and Render Queue APIs; includes universal Python installer (`python install.py`).
   - **`hiteshK03/davinci-resolve-mcp`** — Explores an internal bridge script (`CursorBridge.py`) running inside Resolve's Fusion scripts menu.
   - **`apvlv/davinci-resolve-mcp`** — Streamlined Python/`uv` MCP wrapper for project/timeline/media management and script execution.
3. **Critical Compatibility Gate — Free vs. Studio:**
   - **DaVinci Resolve Studio ($295):** Officially supports **External Scripting** (`Preferences > System > General > External scripting using > Local`), required by standard MCP servers.
   - **DaVinci Resolve Free Edition:** Blackmagic restricts external scripting API connections on Free. Community in-app bridge workarounds (`Workspace > Scripts` → localhost bridge) exist but are fragile across minor Resolve updates.
4. **Windows Setup Prerequisites (when Resolve Studio is installed later):**
   - Python 3.10+ (note: check wheel/API compatibility with Resolve's embedded Python if needed)
   - `RESOLVE_SCRIPT_API="C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting"`
   - `RESOLVE_SCRIPT_LIB="C:\Program Files\Blackmagic Design\DaVinci Resolve\fusionscript.dll"`
   - `PYTHONPATH` including `%RESOLVE_SCRIPT_API%\Modules\`
   - Resolve Studio running with External Scripting set to **Local**
   - Explicit user permission required before installing any community MCP repo.

---

## 3. Documented Alternative Finishing Workflow (Active Now)

Since DaVinci Resolve is not currently installed on this machine, our studio uses a **lossless-ready finishing pipeline** that works 100% locally today AND hands off cleanly to Resolve whenever installed:

1. **Automated Timeline Assembly & Finishing (Active):**
   - Python / Playwright / Blender render high-quality scene clips (`1080×1920`, `60 FPS`).
   - `cinematic-sound-design/scripts/sound_engine.py` handles 3-bus audio mixing, speech ducking, and two-pass `-14 LUFS` / `-1.0 dBTP` mastering.
   - FFmpeg `9.0.2` handles final compositing, color grading (`eq`, `curves`, `lut3d`, `unsharp`), HarfBuzz text shaping, and H.264 `yuv420p` encoding (`crf 18`, `+faststart`).
   - `professional-video-quality-control/scripts/video_qc.py` runs automated frame/audio QC.
2. **Future DaVinci Resolve Handoff (Ready Today):**
   - Run `scripts/resolve_timeline_export.py --project <project.json>` to generate:
     - **FCPXML v1.10** (`.fcpxml`) — imports cleanly into DaVinci Resolve Free & Studio (`File > Import > Timeline`).
     - **CMX 3600 EDL** (`.edl`) — universal timeline interchange fallback.
   - Keep separate video stems + 3 audio stems (`voice.wav`, `music.wav`, `sfx.wav`) so Resolve/Fairlight receives unlocked tracks for final color grading and mix tweaks.
