#!/usr/bin/env python3
"""
Automated test suite for lokkhoj_script_check.py
Covers:
1. Hindi narration (Devanagari word counting & warm-up rejection)
2. Hinglish sentences (detection of mixed Devanagari + Latin)
3. English on-screen text extraction & density warning
4. Timestamps (valid ranges vs. overlapping/invalid ranges)
5. Missing sources (missing URL in ledger, missing [C#] in ledger)
6. Unverified claims & epistemic qualification (ALLEGATION without qualifier fails)
7. Generated-audio duration (WAV duration vs. timeline & effective WPM)
"""

import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from lokkhoj_script_check import check_script  # noqa: E402


def _write_wav(path: Path, duration_sec: float, sample_rate: int = 16000) -> None:
    n_frames = int(duration_sec * sample_rate)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(b"\x00\x00" * n_frames)


def _valid_ledger(path: Path) -> None:
    path.write_text(
        """# Ledger
| Claim ID | Claim Summary | Epistemic Status | Source URL | Source Date | Excerpt / Timestamp / Page | Verification Status |
|---|---|---|---|---|---|---|
| C1 | ECI voter roll figure | `OFFICIAL_RECORD` | https://eci.gov.in/report | 2026-01-15 | "Table 4.2, p. 18" | `VERIFIED` |
| C2 | Petitioner allegation on tender | `ALLEGATION` | https://example.org/petition | 2026-02-10 | "Para 12 of petition" | `CORROBORATED` |
""",
        encoding="utf-8",
    )


def test_hindi_hinglish_onscreen_and_valid_evidence(tmp_path: Path) -> None:
    ledger = tmp_path / "ledger.md"
    _valid_ledger(ledger)

    script = tmp_path / "script.md"
    script.write_text(
        """## Script
| Timecode | Beat | Hindi Narration | Visual & English On-Screen Text |
|---|---|---|---|
| 00:00–00:05 | Hook | भारत के चुनाव में 14 प्रतिशत मतदाता सूची से बाहर थे। [C1] | `[VISUAL: ECI Table]` `[ON-SCREEN: 14% MISSING VOTERS]` |
| 00:05–00:20 | Context | Supreme Court की सुनवाई में यह मुद्दा उठा। `[RE-HOOK]` लेकिन असली सवाल अब शुरू होता है। | `[VISUAL: SC Building]` `[ON-SCREEN: SUPREME COURT HEARING]` |
| 00:20–00:35 | Allegation | याचिका में आरोप लगाया गया है कि टेंडर प्रक्रिया में अनियमितता हुई। [C2] | `[VISUAL: Petition Doc]` `[ON-SCREEN: PETITION ALLEGATION]` |
""",
        encoding="utf-8",
    )

    res = check_script(script, ledger_path=ledger, is_short=True)
    assert res.passed, f"Expected pass, got errors: {res.errors}"
    assert res.metrics["total_words"] > 20
    assert res.metrics["hinglish_sentences"] >= 1
    assert res.metrics["onscreen_cues"] == 3
    assert res.metrics["rehooks"] == 1


def test_warmup_greeting_rejected(tmp_path: Path) -> None:
    script = tmp_path / "warmup.md"
    script.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–00:10 | नमस्कार दोस्तों, आज हम बात करेंगे इस कानून की। `[ON-SCREEN: NEW LAW]` |
""",
        encoding="utf-8",
    )
    res = check_script(script)
    assert not res.passed
    assert any("Warm-up/greeting" in e for e in res.errors)


def test_overlapping_timestamps_fail(tmp_path: Path) -> None:
    script = tmp_path / "bad_tc.md"
    script.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–00:15 | पहला हिस्सा यहाँ समाप्त होता है। `[ON-SCREEN: PART ONE]` |
| 00:10–00:25 | यह समय पिछले हिस्से से टकराता है। |
""",
        encoding="utf-8",
    )
    res = check_script(script)
    assert not res.passed
    assert any("overlapping timecode" in e for e in res.errors)


def test_missing_source_and_unverified_claim_fail(tmp_path: Path) -> None:
    ledger = tmp_path / "bad_ledger.md"
    ledger.write_text(
        """# Ledger
| Claim ID | Claim Summary | Epistemic Status | Source URL | Source Date | Excerpt / Timestamp / Page | Verification Status |
|---|---|---|---|---|---|---|
| C1 | Unsourced claim | `OFFICIAL_RECORD` | not-a-url | 2026-01-15 | "Page 1" | `UNVERIFIED` |
""",
        encoding="utf-8",
    )
    script = tmp_path / "script.md"
    script.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–00:10 | सरकारी रिपोर्ट में 25 करोड़ रुपये का ज़िक्र है। [C1] [C99] `[ON-SCREEN: 25 CRORE]` |
""",
        encoding="utf-8",
    )
    res = check_script(script, ledger_path=ledger)
    assert not res.passed
    assert any("missing or invalid source URL" in e for e in res.errors)
    assert any("UNVERIFIED" in e for e in res.errors)
    assert any("C99" in e and "missing from evidence ledger" in e for e in res.errors)


def test_allegation_without_qualifier_fails(tmp_path: Path) -> None:
    ledger = tmp_path / "ledger.md"
    _valid_ledger(ledger)

    script = tmp_path / "unqualified.md"
    script.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–00:15 | इस टेंडर में भ्रष्टाचार हुआ और नियम तोड़े गए। [C2] `[ON-SCREEN: TENDER ISSUE]` |
""",
        encoding="utf-8",
    )
    res = check_script(script, ledger_path=ledger)
    assert not res.passed
    assert any("ALLEGATION" in e and "without qualifying language" in e for e in res.errors)


def test_generated_audio_duration_and_drift_warning(tmp_path: Path) -> None:
    wav_dir = tmp_path / "wavs"
    wav_dir.mkdir()
    _write_wav(wav_dir / "scene_01.wav", 12.0)
    _write_wav(wav_dir / "scene_02.wav", 18.0)  # total = 30.0s vs 15.0s timeline

    script = tmp_path / "script.md"
    script.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–00:15 | संविधान के अनुच्छेद 324 के तहत चुनाव आयोग को स्वतंत्र अधिकार प्राप्त हैं। `[ON-SCREEN: ARTICLE 324]` |
""",
        encoding="utf-8",
    )
    # Without ledger, numerical/article claim still triggers missing [C#] error; add [C1] + valid ledger
    ledger = tmp_path / "ledger.md"
    _valid_ledger(ledger)
    script.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–00:15 | संविधान के अनुच्छेद 324 के तहत चुनाव आयोग को स्वतंत्र अधिकार प्राप्त हैं। [C1] `[ON-SCREEN: ARTICLE 324]` |
""",
        encoding="utf-8",
    )
    res = check_script(script, ledger_path=ledger, audio_path=wav_dir)
    assert res.passed
    assert res.metrics["actual_audio_sec"] == 30.0
    assert res.metrics["effective_wpm"] is not None
    assert any("drifts" in w for w in res.warnings)


def test_non_speech_timing_breakdown_and_unaccounted_gap(tmp_path: Path) -> None:
    ledger = tmp_path / "ledger.md"
    _valid_ledger(ledger)

    # Script with explicit non-speech tags accounting for extra timeline time
    script_tagged = tmp_path / "tagged.md"
    script_tagged.write_text(
        """## Script
| Timecode | Hindi Narration & Beats | Visual & Audio Cues |
|---|---|---|
| 00:00–00:10 | भारत के चुनाव में 14 प्रतिशत मतदाता सूची से बाहर थे। [C1] | `[VISUAL: ECI Table]` `[SILENT_VISUAL: 3s]` `[PAUSE: 2s]` `[ON-SCREEN: 14% MISSING]` |
| 00:12–00:24 | अब मुख्य सवाल अदालत के सामने है। | `[MUSIC_ONLY: 6s]` `[PAUSE: 2s]` |
""",
        encoding="utf-8",
    )
    res_tagged = check_script(script_tagged, ledger_path=ledger)
    assert res_tagged.passed
    assert res_tagged.metrics["silent_visual_sec"] == 3.0
    assert res_tagged.metrics["music_only_sec"] == 6.0
    assert res_tagged.metrics["dramatic_pause_sec"] == 4.0
    assert res_tagged.metrics["timeline_gap_sec"] == 2.0

    # Script with 60s timeline but only ~10s of speech and no non-speech tags -> unaccounted warning
    script_untagged = tmp_path / "untagged.md"
    script_untagged.write_text(
        """## Script
| Timecode | Hindi Narration & Beats |
|---|---|
| 00:00–01:00 | भारत के चुनाव में 14 प्रतिशत मतदाता सूची से बाहर थे। [C1] `[ON-SCREEN: 14% MISSING]` |
""",
        encoding="utf-8",
    )
    res_untagged = check_script(script_untagged, ledger_path=ledger)
    assert res_untagged.passed
    assert res_untagged.metrics["unaccounted_time_sec"] > 40.0
    assert any("unaccounted" in w for w in res_untagged.warnings)
