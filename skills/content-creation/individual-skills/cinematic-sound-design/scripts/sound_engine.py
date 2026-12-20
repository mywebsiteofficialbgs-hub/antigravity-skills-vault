"""Procedural 48 kHz studio sound synthesizer, 3-bus stem mixer & FFmpeg -14 LUFS masterer.

Zero external audio deps beyond NumPy + stdlib wave + FFmpeg.
"""
from __future__ import annotations

import json
import math
import subprocess
import wave
from pathlib import Path
from typing import Sequence

import numpy as np

SR = 48000
FFMPEG_BIN = r"S:\ffmpeg\bin\ffmpeg.exe" if Path(r"S:\ffmpeg\bin\ffmpeg.exe").exists() else "ffmpeg"


def _t(dur: float) -> np.ndarray:
    return np.linspace(0.0, dur, max(1, int(SR * dur)), endpoint=False, dtype=np.float32)


def _fade(sig: np.ndarray, in_ms: float = 4.0, out_ms: float = 12.0) -> np.ndarray:
    n_in = min(len(sig) // 2, int(SR * in_ms / 1000.0))
    n_out = min(len(sig) // 2, int(SR * out_ms / 1000.0))
    out = sig.copy()
    if n_in > 0:
        out[:n_in] *= np.linspace(0.0, 1.0, n_in, dtype=np.float32)
    if n_out > 0:
        out[-n_out:] *= np.linspace(1.0, 0.0, n_out, dtype=np.float32)
    return out


def _lowpass_simple(sig: np.ndarray, alpha: float) -> np.ndarray:
    """Fast 1-pole low-pass filter using scipy-free recurrence (alpha in 0..1, smaller = darker)."""
    # Vectorized via chunked FFT soft LP for speed on 48kHz buffers
    n = len(sig)
    spec = np.fft.rfft(sig)
    freqs = np.linspace(0.0, 1.0, len(spec), dtype=np.float32)
    cutoff = max(0.005, min(0.95, alpha))
    resp = 1.0 / (1.0 + (freqs / cutoff) ** 4)
    return np.fft.irfft(spec * resp, n=n).astype(np.float32)


def _bandpass_simple(sig: np.ndarray, lo_hz: float, hi_hz: float) -> np.ndarray:
    n = len(sig)
    spec = np.fft.rfft(sig)
    freqs = np.fft.rfftfreq(n, 1.0 / SR).astype(np.float32)
    lo = np.clip((freqs - lo_hz * 0.6) / max(1.0, lo_hz * 0.8), 0.0, 1.0)
    hi = np.clip((hi_hz * 1.4 - freqs) / max(1.0, hi_hz * 0.8), 0.0, 1.0)
    return np.fft.irfft(spec * lo * hi, n=n).astype(np.float32)


# ---------------------------------------------------------------------------
# Original Royalty-Free Sound Palette (Mono float32)
# ---------------------------------------------------------------------------
def synth_sfx(kind: str, seed: int = 1, dur: float | None = None) -> np.ndarray:
    rng = np.random.default_rng(seed)
    if kind == "sub_808":
        t = _t(dur or 0.55)
        f = 42.0 + 130.0 * np.exp(-t * 19.0)
        ph = 2.0 * np.pi * np.cumsum(f) / SR
        return _fade(np.tanh(1.5 * np.sin(ph) * np.exp(-t * 4.5)), 2, 40) * 0.85
    if kind == "kick":
        t = _t(dur or 0.24)
        f = 50.0 + 140.0 * np.exp(-t * 32.0)
        ph = 2.0 * np.pi * np.cumsum(f) / SR
        click = rng.normal(0, 0.25, len(t)).astype(np.float32) * np.exp(-t * 140.0)
        return _fade(np.tanh(1.3 * (np.sin(ph) * np.exp(-t * 11.0) + click)), 1, 15) * 0.8
    if kind == "snare":
        t = _t(dur or 0.19)
        body = np.sin(2.0 * np.pi * 185.0 * t) * np.exp(-t * 24.0) * 0.45
        noise = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 900, 6800) * np.exp(-t * 17.0) * 0.65
        return _fade(body + noise, 1, 18) * 0.65
    if kind == "hat":
        t = _t(dur or 0.06)
        noise = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 6200, 14500)
        return _fade(noise * np.exp(-t * 65.0), 1, 8) * 0.35
    if kind == "stone_thud":
        t = _t(dur or 0.34)
        f = 62.0 + 55.0 * np.exp(-t * 22.0)
        ph = 2.0 * np.pi * np.cumsum(f) / SR
        grit = _lowpass_simple(rng.normal(0, 0.5, len(t)).astype(np.float32), 0.04) * np.exp(-t * 20.0)
        return _fade(np.tanh(1.2 * (np.sin(ph) * np.exp(-t * 10.0) + grit)), 2, 35) * 0.72
    if kind == "wood_tap":
        t = _t(dur or 0.11)
        sig = (np.sin(2 * np.pi * 340 * t) + 0.55 * np.sin(2 * np.pi * 760 * t)) * np.exp(-t * 42.0)
        return _fade(sig, 1, 10) * 0.55
    if kind == "tick":
        t = _t(dur or 0.05)
        sig = (np.sin(2 * np.pi * 1950 * t) + 0.4 * np.sin(2 * np.pi * 3100 * t)) * np.exp(-t * 95.0)
        return _fade(sig, 1, 6) * 0.38
    if kind == "tock":
        t = _t(dur or 0.055)
        sig = (np.sin(2 * np.pi * 1420 * t) + 0.35 * np.sin(2 * np.pi * 2400 * t)) * np.exp(-t * 85.0)
        return _fade(sig, 1, 6) * 0.38
    if kind == "key_click":
        t = _t(dur or 0.045)
        n = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 1800, 6200) * np.exp(-t * 120.0)
        b = np.sin(2 * np.pi * 620 * t) * np.exp(-t * 95.0) * 0.4
        return _fade(n + b, 1, 5) * 0.42
    if kind == "pop":
        t = _t(dur or 0.09)
        f = 320.0 + 480.0 * np.exp(-t * 36.0)
        return _fade(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34.0), 1, 8) * 0.48
    if kind == "paper_flutter":
        t = _t(dur or 0.24)
        n = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 700, 4800)
        env = np.maximum(0.0, np.sin(np.pi * np.linspace(0, 1, len(t), dtype=np.float32))) ** 0.8
        mod = 0.65 + 0.35 * np.sin(2 * np.pi * 24.0 * t)
        return _fade(n * env * mod, 6, 20) * 0.35
    if kind == "whoosh":
        d = dur or 0.38
        t = _t(d)
        n = rng.normal(0, 1, len(t)).astype(np.float32)
        env = np.maximum(0.0, np.sin(np.pi * np.linspace(0, 1, len(t), dtype=np.float32))) ** 1.4
        # Swept-ish texture via mixing low + high noise envelopes
        lo = _bandpass_simple(n, 180, 900)
        hi = _bandpass_simple(n, 900, 4200)
        ramp = np.linspace(0.2, 1.0, len(t), dtype=np.float32)
        return _fade((lo * (1.2 - ramp) + hi * ramp) * env, 12, 30) * 0.48
    if kind == "metal_sweep":
        d = dur or 0.42
        t = _t(d)
        f = 680.0 + 1850.0 * (t / d) ** 1.6
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
        hiss = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 1800, 8200) * 0.35
        env = np.maximum(0.0, np.sin(np.pi * np.linspace(0, 1, len(t), dtype=np.float32))) ** 1.1
        return _fade((tone + hiss) * env, 8, 25) * 0.36
    if kind == "shimmer":
        d = dur or 0.65
        t = _t(d)
        sig = np.zeros_like(t)
        for freq, amp in [(880, 0.35), (1318.5, 0.28), (1760, 0.2), (2637, 0.14)]:
            sig += np.sin(2 * np.pi * freq * t + seed) * amp * np.exp(-t * 4.0)
        return _fade(sig, 8, 60) * 0.38
    if kind == "glitch_stutter":
        t = _t(dur or 0.22)
        raw = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 500, 7500)
        gate = ((np.sin(2 * np.pi * 42.0 * t) > 0).astype(np.float32))
        return _fade(raw * gate * 0.55 + np.sin(2 * np.pi * 120.0 * t) * 0.25, 2, 12) * 0.45
    if kind == "riser":
        d = dur or 1.4
        t = _t(d)
        p = (t / d) ** 2.1
        f = 95.0 + 1150.0 * p
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.28
        air = _bandpass_simple(rng.normal(0, 1, len(t)).astype(np.float32), 500, 6200) * 0.45
        return _fade((tone + air) * p, 20, 18) * 0.55
    if kind == "stop_chord":
        d = dur or 1.6
        t = _t(d)
        freqs = [110.0, 164.81, 220.0, 261.63, 329.63]  # Am9 warm resolve
        sig = sum(np.sin(2 * np.pi * f * t) + 0.22 * np.sin(4 * np.pi * f * t) for f in freqs) / len(freqs)
        return _fade(sig * np.exp(-t * 2.1), 10, 180) * 0.55
    raise ValueError(f"Unknown SFX kind: {kind}")


def build_continuous_beat(
    duration_s: float,
    bpm: float = 120.0,
    dropout_ranges: Sequence[tuple[float, float]] = (),
    root_hz: float = 55.0,
    style: str = "pulse",
) -> np.ndarray:
    """Build an unbroken BPM-locked stereo underscore (never restarts across scenes)."""
    n = int(SR * duration_s)
    buf = np.zeros(n, dtype=np.float32)
    beat = 60.0 / bpm
    kick = synth_sfx("kick")
    snare = synth_sfx("snare")
    hat = synth_sfx("hat")

    def in_dropout(sec: float) -> bool:
        return any(a <= sec < b for a, b in dropout_ranges)

    def place(clip: np.ndarray, sec: float, gain: float) -> None:
        i0 = int(sec * SR)
        if i0 >= n or i0 < 0:
            return
        i1 = min(n, i0 + len(clip))
        buf[i0:i1] += clip[: i1 - i0] * gain

    # Subtle harmonic drone bed so track feels cohesive continuously
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float32)
    if style == "ambient":
        drone = (
            np.sin(2 * np.pi * root_hz * t) * 0.45
            + np.sin(2 * np.pi * (root_hz * 1.5) * t) * 0.26
            + np.sin(2 * np.pi * (root_hz * 2.0) * t) * 0.14
        )
        lfo = 0.78 + 0.22 * np.sin(2 * np.pi * 0.16 * t)
        buf += _fade(drone * lfo * 0.28, 120, 450)
        # Soft gentle pulse only
        step = 0
        while step * beat * 2 < duration_s:
            sec = step * beat * 2
            if not in_dropout(sec):
                place(synth_sfx("stone_thud", seed=step), sec, 0.14)
            step += 1
    else:
        # Subtle bass chord bed
        chord_freqs = [root_hz, root_hz * 1.5, root_hz * 1.189]
        pad = sum(np.sin(2 * np.pi * f * t) for f in chord_freqs) / len(chord_freqs)
        buf += _fade(pad * 0.16, 60, 280)
        step = 0
        while step * (beat * 0.5) < duration_s:
            sec = step * (beat * 0.5)
            if not in_dropout(sec):
                pos = step % 8
                if pos in (0, 3, 6):
                    place(kick, sec, 0.42 if pos == 0 else 0.28)
                if pos in (2, 6):
                    place(snare, sec, 0.22)
                place(hat, sec, 0.12 if step % 2 == 0 else 0.08)
            step += 1
    # Mute inside dropout windows with smooth short ramp
    for a, b in dropout_ranges:
        i0, i1 = max(0, int(a * SR)), min(n, int(b * SR))
        if i1 > i0:
            buf[i0:i1] *= 0.08
    return np.stack([buf, buf], axis=-1)


def _place_stereo(bus: np.ndarray, mono: np.ndarray, time_s: float, gain: float, pan: float = 0.0) -> None:
    n = bus.shape[0]
    i0 = int(round(time_s * SR))
    if i0 < 0 or i0 >= n:
        return
    i1 = min(n, i0 + len(mono))
    chunk = mono[: i1 - i0] * gain
    gl = math.sqrt(0.5 * (1.0 - max(-0.85, min(0.85, pan))))
    gr = math.sqrt(0.5 * (1.0 + max(-0.85, min(0.85, pan))))
    bus[i0:i1, 0] += chunk * gl * 1.414
    bus[i0:i1, 1] += chunk * gr * 1.414


def build_speech_duck_envelope(voice_mono: np.ndarray, duck_db: float = -8.0, attack_s: float = 0.06, release_s: float = 0.28) -> np.ndarray:
    """Compute smooth gain multiplier ducking music/SFX wherever voice is active."""
    win = max(1, int(SR * 0.04))
    env = np.convolve(np.abs(voice_mono), np.ones(win, dtype=np.float32) / win, mode="same")
    active = (env > 0.015).astype(np.float32)
    # Smooth release/attack via box smoothing
    sm_win = max(1, int(SR * release_s * 0.6))
    smooth = np.convolve(active, np.ones(sm_win, dtype=np.float32) / sm_win, mode="same")
    smooth = np.clip(smooth * 1.8, 0.0, 1.0)
    duck_lin = 10.0 ** (duck_db / 20.0)
    return 1.0 - smooth * (1.0 - duck_lin)


def write_wav_stereo(path: Path, stereo: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(stereo, -0.99, 0.99)
    pcm16 = (pcm * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())


def master_loudnorm_ffmpeg(in_wav: Path, out_wav: Path, target_lufs: float = -14.0, true_peak: float = -1.0, lra: float = 8.0) -> dict:
    """Run FFmpeg two-pass EBU R128 loudnorm to exact social delivery targets."""
    p1 = subprocess.run(
        [FFMPEG_BIN, "-y", "-i", str(in_wav), "-af", f"loudnorm=I={target_lufs}:TP={true_peak}:LRA={lra}:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    txt = p1.stderr
    js_start = txt.rfind("{")
    js_end = txt.rfind("}")
    stats = {}
    if js_start != -1 and js_end != -1:
        stats = json.loads(txt[js_start : js_end + 1])
    if stats:
        af = (
            f"loudnorm=I={target_lufs}:TP={true_peak}:LRA={lra}:"
            f"measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}:"
            f"measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}:"
            f"offset={stats['target_offset']}:linear=true"
        )
    else:
        af = f"loudnorm=I={target_lufs}:TP={true_peak}:LRA={lra}"
    subprocess.run([FFMPEG_BIN, "-y", "-i", str(in_wav), "-af", af, "-ar", str(SR), "-c:a", "pcm_s16le", str(out_wav)], check=True, capture_output=True)
    return stats


def mix_timeline_audio(
    duration_s: float,
    cues: Sequence[dict],
    out_wav: Path,
    music_mode: str = "pulse",
    bpm: float = 120.0,
    dropout_ranges: Sequence[tuple[float, float]] = (),
    voice_stereo: np.ndarray | None = None,
    target_lufs: float = -14.0,
    music_gain: float = 0.42,
    hits_gain: float = 0.65,
    ui_gain: float = 0.45,
    foley_gain: float = 0.50,
    root_hz: float = 55.0,
) -> Path:
    """Mix 3 separate SFX buses + continuous music bed + optional voice stem -> -14 LUFS master WAV."""
    n = int(SR * duration_s)
    hits_bus = np.zeros((n, 2), dtype=np.float32)
    ui_bus = np.zeros((n, 2), dtype=np.float32)
    foley_bus = np.zeros((n, 2), dtype=np.float32)
    bus_map = {"hits": hits_bus, "ui": ui_bus, "foley": foley_bus}

    for idx, cue in enumerate(cues):
        kind = cue["kind"]
        t_s = float(cue["t"])
        gain = float(cue.get("gain", 0.7))
        pan = float(cue.get("pan", 0.0))
        bus_name = cue.get("bus", "foley")
        dur = cue.get("dur")
        clip = synth_sfx(kind, seed=idx + 1, dur=dur)
        _place_stereo(bus_map.get(bus_name, foley_bus), clip, t_s, gain, pan)

    music = np.zeros((n, 2), dtype=np.float32) if music_mode == "foley_only" else build_continuous_beat(
        duration_s, bpm=bpm, dropout_ranges=dropout_ranges, root_hz=root_hz, style=music_mode
    ) * music_gain

    sfx_sum = hits_bus * hits_gain + ui_bus * ui_gain + foley_bus * foley_gain
    voice = np.zeros((n, 2), dtype=np.float32)
    if voice_stereo is not None:
        m = min(n, voice_stereo.shape[0])
        voice[:m] = voice_stereo[:m]
        v_mono = voice.mean(axis=1)
        music *= build_speech_duck_envelope(v_mono, duck_db=-9.5)[:, None]
        sfx_sum *= build_speech_duck_envelope(v_mono, duck_db=-10.0)[:, None]

    raw_mix = voice + music + sfx_sum
    assert np.isfinite(raw_mix).all(), "Non-finite samples detected in audio mix!"
    peak = float(np.max(np.abs(raw_mix)))
    if peak > 0.92:
        raw_mix *= 0.92 / peak
    tmp_wav = out_wav.with_name(out_wav.stem + "_premaster.wav")
    write_wav_stereo(tmp_wav, raw_mix)
    master_loudnorm_ffmpeg(tmp_wav, out_wav, target_lufs=target_lufs, true_peak=-1.8)
    tmp_wav.unlink(missing_ok=True)
    return out_wav


if __name__ == "__main__":
    # Self-check: synthesize + mix + master to -14 LUFS
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "test_mix.wav"
        mix_timeline_audio(
            3.0,
            [{"t": 0.2, "kind": "stone_thud", "bus": "hits"}, {"t": 0.8, "kind": "whoosh", "bus": "foley"}, {"t": 1.6, "kind": "pop", "bus": "ui"}],
            out,
            music_mode="pulse",
            bpm=120.0,
            dropout_ranges=[(0.85, 1.0)],
        )
        assert out.exists() and out.stat().st_size > 100000
    print("sound_engine self-check PASSED")
