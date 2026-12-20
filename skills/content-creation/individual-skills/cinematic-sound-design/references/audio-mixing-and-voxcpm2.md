# Audio Mixing Targets & VoxCPM2 Integration

## Loudness & Ducking Targets

| Metric | Social Vertical (Reels / Shorts) | Long-Form Documentary |
|---|---|---|
| Integrated Loudness | **`-14.0 LUFS`** (±0.8) | **`-14.0 LUFS`** (±0.8) |
| True Peak Ceiling | **`≤ -1.0 dBTP`** | **`≤ -1.0 dBTP`** |
| Sample Rate / Channels | `48 kHz`, Stereo (AAC 192–256 kbps) | `48 kHz`, Stereo (AAC 256 kbps) |
| Music Ducking Under Speech | `-6 dB` to `-10.5 dB` | `-10 dB` to `-14 dB` |
| SFX Ducking Under Speech | `-10 dB` | `-10 dB` to `-12 dB` |
| Voice Clearance vs Bed/SFX | **`≥ 10.6 dB`** (target `13 dB`) | **`≥ 13 dB`** |

## Dynamic BPM Grid Fitting
To land cuts naturally on eighth notes without altering natural voice pacing:
- Choose `BPM = (60 * N_beats) / target_span_seconds` inside a musical feel band (e.g., `116–142 BPM` for punchy explainers/posters, `84–104 BPM` for reflective documentaries).
- Use 1-beat drum drop-outs immediately before scene slams so the 808 + zoom feel twice as massive without raising peak volume!

## Preserved LOKKHOJ Audio Infrastructure
- **VoxCPM2 Profile:** `C:\Users\Harsh Singh\.gemini\antigravity\scratch\LOKKHOJ-CREATIVE-STUDIO\profiles\voice_03_voxcpm2_deep_baritone.json`
- **Worker:** `C:\Users\Harsh Singh\.gemini\antigravity\scratch\Political-Explainer-Studio\scripts\voxcpm2_worker.py`
- **Venv Python:** `S:\LOKKHOJ_AUDIO_STORE\venvs\env_voxcpm\Scripts\python.exe`
- **Mastering Presets:** `C:\Users\Harsh Singh\.gemini\antigravity\scratch\LOKKHOJ_AUDIO_ENGINE\audio_presets\presets.json`
- **Pronunciation Dict:** `C:\Users\Harsh Singh\.gemini\antigravity\scratch\LOKKHOJ_AUDIO_ENGINE\pronunciation_dictionary\lokkhoj_dict.json`
- **STRICTLY EXCLUDED:** Piper TTS (`pratham_runner.py`, `hi_IN-pratham-medium.onnx`) and personal voice clones on LOKKHOJ projects.
