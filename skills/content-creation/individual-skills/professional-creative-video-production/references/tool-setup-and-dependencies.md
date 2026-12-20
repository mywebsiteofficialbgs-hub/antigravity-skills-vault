# Tool Setup, Paths & Hardware Envelope

Verified on this workstation on **2026-12-20**.

---

## Hardware Envelope (Design Renders Around This)

| Component | Spec | Practical Impact |
|---|---|---|
| CPU | Intel Core i3-7020U (2 cores / 4 threads @ 2.30 GHz) | Keep procedural renders vector/NumPy-optimized; avoid giant 4K multi-pass renders |
| RAM | **3.87 GB total** | Stream frames directly via pipe to FFmpeg — never hold full video frames in RAM; run Remotion/Chromium at `--concurrency=2` |
| GPU | Intel HD Graphics 620 (integrated) | Use Blender **`BLENDER_EEVEE`** (not Cycles GPU); keep samples 16–32 for fast, crisp stylized/studio 3D |
| Drive `C:` | ~29.3 GB free | Keep skills & tiny scripts only; avoid large render caches |
| Drive `S:` | ~52.9 GB free | Route heavy test renders, intermediate PNG sequences, and model weights to `S:\` |

---

## Verified Installed Tools

| Tool | Exact Path / Version | Status |
|---|---|---|
| **Blender** | `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe` (**5.3.0**; headless engine: `BLENDER_EEVEE`) | Ready |
| **FFmpeg / FFprobe** | `S:\ffmpeg\bin\ffmpeg.exe` & `ffprobe.exe` (**9.0.2**, includes `libx264`, `libx265`, `libass`, `libharfbuzz`, `libfribidi`, `librubberband`, `loudnorm`, `ebur128`) | Ready |
| **Python** | `C:\Users\Harsh Singh\AppData\Local\Python\pythoncore-3.14-64\python.exe` (**3.14.7**) | Ready |
| **Python libs installed** | `PIL` (Pillow), `numpy`, `cv2` (OpenCV), `shapely`, `playwright` | Ready |
| **Node.js / npm / npx** | `C:\Program Files\nodejs\node.exe` | Ready |
| **Git** | `C:\Program Files\Git\cmd\git.exe` (remote auth verified for `mywebsiteofficialbgs-hub/antigravity-skills-vault`) | Ready |
| **VoxCPM2 Voice Workflow** | `C:\Users\Harsh Singh\.gemini\antigravity\scratch\Political-Explainer-Studio\scripts\voxcpm2_worker.py` via `S:\LOKKHOJ_AUDIO_STORE\venvs\env_voxcpm\Scripts\python.exe` | Ready |
| **Hinglish Pron. Dict** | `C:\Users\Harsh Singh\.gemini\antigravity\scratch\LOKKHOJ_AUDIO_ENGINE\pronunciation_dictionary\lokkhoj_dict.json` | Ready |
| **DaVinci Resolve** | Not installed locally | Alternative workflow active |

### Verified Local System Fonts (`C:\Windows\Fonts\`)
- **Editorial Serif:** `georgia.ttf`, `georgiab.ttf`, `georgiai.ttf`, `georgiaz.ttf`, `constan.ttf`, `constanb.ttf`, `cambriab.ttf`
- **Impact / Display:** `impact.ttf`, `ariblk.ttf`, `bahnschrift.ttf`, `trebucbd.ttf`
- **Clean Sans:** `seguibl.ttf`, `seguisb.ttf`, `arialbd.ttf`, `calibrib.ttf`, `tahomabd.ttf`, `verdanab.ttf`
- **Mono / Technical:** `consola.ttf`, `consolab.ttf`
- **Hindi / Devanagari:** `Nirmala.ttf`, `NirmalaB.ttf`, `NirmalaS.ttf`, `mangal.ttf`, `mangalb.ttf` (use FFmpeg HarfBuzz/libass for accurate conjuncts!)

---

## Optional Future Upgrades (Install Only If Needed)

- **Audio/STT helpers:** `pip install scipy soundfile faster-whisper` (enables local word-level timestamp alignment & STT pronunciation scoring against scripts — check disk space on `C:` and route pip cache to `S:\pip_cache`).
- **Remotion:** `npx create-video@latest` on `S:\` when complex React-based timeline videos are requested (run with `--concurrency=2`).
- **DaVinci Resolve Studio:** Only if advanced interactive color grading / Fairlight + external MCP scripting is desired later.
