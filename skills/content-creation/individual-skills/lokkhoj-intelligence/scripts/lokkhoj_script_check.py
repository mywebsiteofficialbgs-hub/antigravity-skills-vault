#!/usr/bin/env python3
"""
LOKKHOJ Script & Evidence Validator (lokkhoj_script_check.py)
MIT License — Copyright (c) 2026 LOKKHOJ Intelligence Contributors

Validates LOKKHOJ Hindi/Hinglish documentary and Short scripts:
1. Devanagari + Latin spoken-word extraction (excluding [VISUAL:], [ON-SCREEN:], [EVIDENCE:] tags).
2. English [ON-SCREEN: ...] text extraction & density check.
3. Timecode parsing (MM:SS-MM:SS or HH:MM:SS-HH:MM:SS) and monotonic ordering check.
4. Adaptive WPM pacing estimate + actual generated Piper Pratham WAV duration check.
5. Opening warm-up / greeting check and [RE-HOOK] spacing check.
6. Strict claim-to-evidence mapping against evidence_ledger.md, including
   epistemic-status qualification checks (ALLEGATION/INVESTIGATION/CHARGES_FILED).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import wave
from dataclasses import dataclass, field
from pathlib import Path

VALID_EPISTEMIC = {
    "ALLEGATION",
    "INVESTIGATION",
    "CHARGES_FILED",
    "COURT_OBSERVATION",
    "FINAL_JUDGMENT",
    "OFFICIAL_RECORD",
}

VALID_VERIFICATION = {
    "VERIFIED",
    "CORROBORATED",
    "SINGLE_SOURCE",
    "DISPUTED",
    "UNVERIFIED",
}

WARMUP_PATTERNS = [
    r"नमस्कार\s+दोस्तों",
    r"स्वागत\s+है\s+आपका",
    r"आज\s+हम\s+बात\s+करेंगे",
    r"इस\s+वीडियो\s+में\s+हम\s+जानेंगे",
    r"\bwelcome\s+to\b",
    r"\bin\s+this\s+video\b",
    r"\bhello\s+friends\b",
]

QUALIFYING_WORDS = [
    "आरोप", "दावा", "याचिका", "जाँच", "जांच", "अनुसार", "चार्जशीट", "आरोपपत्र",
    "कथित", "संभावित", "allege", "alleged", "claimed", "petition", "investigation",
    "inquiry", "probe", "chargesheet", "according to",
]

CUE_TAG_RE = re.compile(
    r"\[(?:VISUAL|ON-SCREEN|EVIDENCE|PACING|CTA|RE-HOOK|GRAPHIC|SILENT_VISUAL|MUSIC_ONLY|PAUSE)\s*:?\s*[^\]]*\]",
    re.IGNORECASE,
)
SILENT_VISUAL_RE = re.compile(r"\[SILENT_VISUAL:\s*(\d+(?:\.\d+)?)\s*s?\]", re.IGNORECASE)
MUSIC_ONLY_RE = re.compile(r"\[MUSIC_ONLY:\s*(\d+(?:\.\d+)?)\s*s?\]", re.IGNORECASE)
PAUSE_RE = re.compile(r"\[PAUSE:\s*(\d+(?:\.\d+)?)\s*s?\]", re.IGNORECASE)
ONSCREEN_RE = re.compile(r"\[ON-SCREEN:\s*([^\]]+)\]", re.IGNORECASE)
CLAIM_ID_RE = re.compile(r"\[?(C\d+)\]?")
TIMECODE_RANGE_RE = re.compile(r"(\d{1,2}:\d{2}(?::\d{2})?)\s*[–\-—]\s*(\d{1,2}:\d{2}(?::\d{2})?)")
NUMBER_CLAIM_RE = re.compile(r"(?:\b\d+(?:[.,]\d+)?\s*(?:%|प्रतिशत|करोड़|लाख|हज़ार|हजार|crore|lakh|billion|million)\b|\bअनुच्छेद\s*\d+|\barticle\s*\d+)", re.IGNORECASE)
DEVANAGARI_WORD_RE = re.compile(r"[\u0900-\u097F]+|[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")


@dataclass
class LedgerEntry:
    claim_id: str
    summary: str
    epistemic: str
    url: str
    date: str
    excerpt: str
    verification: str


@dataclass
class ScriptRow:
    start_sec: float | None
    end_sec: float | None
    narration_raw: str
    spoken_text: str
    onscreen_texts: list[str]
    claim_ids: list[str]
    has_rehook: bool
    has_visual: bool
    silent_visual_sec: float = 0.0
    music_only_sec: float = 0.0
    pause_sec: float = 0.0


@dataclass
class CheckResult:
    passed: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    metrics: dict = field(default_factory=dict)


def parse_timecode(tc: str) -> float:
    parts = [int(p) for p in tc.strip().split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(f"Invalid timecode: {tc}")


def split_sentences(text: str) -> list[str]:
    # Support Devanagari danda (।), period, ?, !
    parts = re.split(r"[।.?!]+", text)
    return [p.strip() for p in parts if p.strip()]


def count_words(text: str) -> int:
    return len(DEVANAGARI_WORD_RE.findall(text))


def is_hinglish_sentence(sentence: str) -> bool:
    has_dev = bool(re.search(r"[\u0900-\u097F]", sentence))
    has_lat = bool(re.search(r"[A-Za-z]{2,}", sentence))
    return has_dev and has_lat


def parse_evidence_ledger(ledger_path: Path) -> tuple[dict[str, LedgerEntry], list[str]]:
    errors: list[str] = []
    entries: dict[str, LedgerEntry] = {}
    text = ledger_path.read_text(encoding="utf-8")
    for idx, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 7:
            continue
        cid = cells[0].strip("` ")
        if not re.fullmatch(r"C\d+", cid):
            continue
        epistemic = cells[2].strip("` ")
        url = cells[3].strip("` ")
        date = cells[4].strip("` ")
        excerpt = cells[5].strip()
        verification = cells[6].strip("` ")

        if epistemic not in VALID_EPISTEMIC:
            errors.append(f"Ledger line {idx} ({cid}): invalid epistemic status '{epistemic}'")
        if verification not in VALID_VERIFICATION:
            errors.append(f"Ledger line {idx} ({cid}): invalid verification status '{verification}'")
        if not re.match(r"^https?://\S+", url):
            errors.append(f"Ledger line {idx} ({cid}): missing or invalid source URL '{url}'")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            errors.append(f"Ledger line {idx} ({cid}): invalid date '{date}' (expected YYYY-MM-DD)")
        if not excerpt or excerpt in {"-", "—"}:
            errors.append(f"Ledger line {idx} ({cid}): missing excerpt/timestamp reference")

        entries[cid] = LedgerEntry(
            claim_id=cid,
            summary=cells[1],
            epistemic=epistemic,
            url=url,
            date=date,
            excerpt=excerpt,
            verification=verification,
        )
    return entries, errors


def parse_script_rows(script_text: str) -> list[ScriptRow]:
    rows: list[ScriptRow] = []
    in_script_section = False

    for line in script_text.splitlines():
        stripped = line.strip()
        if re.match(r"^##\s+.*\bScript\b", stripped, re.IGNORECASE):
            in_script_section = True
            continue
        if in_script_section and stripped.startswith("## ") and "Script" not in stripped:
            in_script_section = False

        if not in_script_section or not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        m_tc = TIMECODE_RANGE_RE.search(cells[0])
        if not m_tc:
            continue

        start_s = parse_timecode(m_tc.group(1))
        end_s = parse_timecode(m_tc.group(2))
        # Support both 2-col (Timecode | Narration+Cues) and 4-col Shorts (Timecode | Beat | Narration | Visual)
        if len(cells) >= 4:
            narration_raw = cells[2]
            visual_raw = cells[3]
            combined_raw = f"{cells[1]} {narration_raw} {visual_raw}"
        else:
            narration_raw = cells[1]
            visual_raw = cells[2] if len(cells) >= 3 else ""
            combined_raw = f"{narration_raw} {visual_raw}"

        onscreen = ONSCREEN_RE.findall(combined_raw)
        claims = list(dict.fromkeys(re.findall(r"\[(C\d+)\]", combined_raw)))
        has_rehook = bool(re.search(r"\[RE-HOOK\]", combined_raw, re.IGNORECASE))
        has_visual = bool(re.search(r"\[VISUAL:", combined_raw, re.IGNORECASE))
        silent_vis = sum(float(x) for x in SILENT_VISUAL_RE.findall(combined_raw))
        music_only = sum(float(x) for x in MUSIC_ONLY_RE.findall(combined_raw))
        pause_s = sum(float(x) for x in PAUSE_RE.findall(combined_raw))

        # Remove cue tags and [C#] markers from spoken narration
        spoken = CUE_TAG_RE.sub(" ", narration_raw)
        spoken = re.sub(r"\[C\d+\]", " ", spoken)
        spoken = re.sub(r"\s+", " ", spoken).strip()

        rows.append(
            ScriptRow(
                start_sec=start_s,
                end_sec=end_s,
                narration_raw=narration_raw,
                spoken_text=spoken,
                onscreen_texts=onscreen,
                claim_ids=claims,
                has_rehook=has_rehook,
                has_visual=has_visual,
                silent_visual_sec=silent_vis,
                music_only_sec=music_only,
                pause_sec=pause_s,
            )
        )
    return rows


def measure_wav_duration(audio_path: Path) -> float:
    if audio_path.is_file():
        with wave.open(str(audio_path), "rb") as wf:
            frames = wf.getnframes()
            rate = wf.getframerate() or 1
            return frames / float(rate)
    if audio_path.is_dir():
        total = 0.0
        for wav in sorted(audio_path.glob("*.wav")):
            with wave.open(str(wav), "rb") as wf:
                frames = wf.getnframes()
                rate = wf.getframerate() or 1
                total += frames / float(rate)
        return total
    raise FileNotFoundError(f"Audio path not found: {audio_path}")


def check_script(
    script_path: Path,
    ledger_path: Path | None = None,
    audio_path: Path | None = None,
    reference_wpm: float = 140.0,
    is_short: bool = False,
) -> CheckResult:
    errors: list[str] = []
    warnings: list[str] = []

    script_text = script_path.read_text(encoding="utf-8")
    rows = parse_script_rows(script_text)

    if not rows:
        errors.append("No time-coded script rows found (expected markdown table rows with MM:SS-MM:SS).")
        return CheckResult(passed=False, errors=errors, warnings=warnings, metrics={})

    # 1. Timestamp monotonicity, gaps & duration breakdown
    prev_end = 0.0
    timeline_gap_sec = 0.0
    for i, r in enumerate(rows):
        if r.start_sec is None or r.end_sec is None or r.end_sec <= r.start_sec:
            errors.append(f"Row {i+1}: invalid timecode range ({r.start_sec}s -> {r.end_sec}s).")
        elif r.start_sec < prev_end - 0.5:
            errors.append(f"Row {i+1}: overlapping timecode ({r.start_sec}s < previous end {prev_end}s).")
        elif r.start_sec > prev_end + 0.5:
            timeline_gap_sec += (r.start_sec - prev_end)
        prev_end = max(prev_end, r.end_sec or 0.0)

    timeline_duration_sec = rows[-1].end_sec or 0.0

    # 2. Spoken narration, Hindi/Hinglish, and English on-screen text
    full_spoken = " ".join(r.spoken_text for r in rows if r.spoken_text)
    total_words = count_words(full_spoken)
    sentences = split_sentences(full_spoken)
    hinglish_count = sum(1 for s in sentences if is_hinglish_sentence(s))
    long_sentences = [s for s in sentences if count_words(s) > 28]
    if long_sentences:
        warnings.append(f"{len(long_sentences)} sentence(s) exceed 28 words; consider splitting for breath/clarity.")

    all_onscreen = [t.strip() for r in rows for t in r.onscreen_texts]
    if not all_onscreen:
        warnings.append("No [ON-SCREEN: ...] English text cues found.")
    for txt in all_onscreen:
        if count_words(txt) > 10:
            warnings.append(f"On-screen text too dense (>10 words): '{txt}'")

    # 3. Warm-up / greeting check in opening row
    first_spoken = rows[0].spoken_text
    for pat in WARMUP_PATTERNS:
        if re.search(pat, first_spoken, re.IGNORECASE):
            errors.append(f"Warm-up/greeting detected in opening hook: matched '{pat}'")

    # 4. Re-hook & visual-reset check
    rehook_count = sum(1 for r in rows if r.has_rehook)
    if len(rows) >= 3 and rehook_count == 0:
        warnings.append("No [RE-HOOK] markers found across multi-beat script.")
    for i, r in enumerate(rows):
        dur = (r.end_sec or 0) - (r.start_sec or 0)
        if not is_short and dur > 60 and not r.has_visual and not r.has_rehook:
            warnings.append(f"Row {i+1} ({dur:.0f}s) exceeds 60s without [VISUAL:] or [RE-HOOK] reset.")

    # 5. Adaptive WPM, non-speech breakdown & Piper audio calibration
    est_speech_sec = (total_words / reference_wpm) * 60.0 if reference_wpm > 0 else 0.0
    silent_visual_sec = sum(r.silent_visual_sec for r in rows)
    music_only_sec = sum(r.music_only_sec for r in rows)
    dramatic_pause_sec = sum(r.pause_sec for r in rows)
    accounted_sec = est_speech_sec + silent_visual_sec + music_only_sec + dramatic_pause_sec + timeline_gap_sec
    unaccounted_time_sec = timeline_duration_sec - accounted_sec

    if abs(unaccounted_time_sec) > 8.0 and (abs(unaccounted_time_sec) / max(timeline_duration_sec, 1.0)) > 0.15:
        warnings.append(
            f"Timing breakdown shows {unaccounted_time_sec:+.1f}s unaccounted vs timeline "
            f"({timeline_duration_sec:.1f}s total = {est_speech_sec:.1f}s speech + "
            f"{silent_visual_sec:.1f}s silent visual + {music_only_sec:.1f}s music-only + "
            f"{dramatic_pause_sec:.1f}s pauses + {timeline_gap_sec:.1f}s gaps). "
            f"Tag intentional non-speech beats with [SILENT_VISUAL: Xs], [MUSIC_ONLY: Xs], or [PAUSE: Xs]."
        )

    actual_audio_sec: float | None = None
    effective_wpm: float | None = None

    if audio_path is not None:
        actual_audio_sec = measure_wav_duration(audio_path)
        if actual_audio_sec > 0:
            effective_wpm = (total_words / actual_audio_sec) * 60.0
            expected_non_speech = silent_visual_sec + music_only_sec + dramatic_pause_sec
            expected_total = actual_audio_sec + expected_non_speech
            drift_pct = abs(expected_total - timeline_duration_sec) / max(timeline_duration_sec, 1.0) * 100.0
            if drift_pct > 15.0 and abs(expected_total - timeline_duration_sec) > 5.0:
                warnings.append(
                    f"Actual audio ({actual_audio_sec:.1f}s) + tagged non-speech ({expected_non_speech:.1f}s) = "
                    f"{expected_total:.1f}s drifts {drift_pct:.1f}% from timecoded script ({timeline_duration_sec:.1f}s). "
                    f"Effective Piper WPM: {effective_wpm:.1f}."
                )

    # 6. Strict Claim-to-Evidence & Epistemic Checks
    cited_ids = [cid for r in rows for cid in r.claim_ids]
    ledger_entries: dict[str, LedgerEntry] = {}
    if ledger_path is not None:
        ledger_entries, ledger_errs = parse_evidence_ledger(ledger_path)
        errors.extend(ledger_errs)

        for cid in dict.fromkeys(cited_ids):
            if cid not in ledger_entries:
                errors.append(f"Citation [{cid}] in script is missing from evidence ledger.")
            else:
                entry = ledger_entries[cid]
                if entry.verification == "UNVERIFIED":
                    errors.append(f"Claim [{cid}] is marked UNVERIFIED in evidence ledger.")
                elif entry.verification in {"SINGLE_SOURCE", "DISPUTED"}:
                    warnings.append(f"Claim [{cid}] is {entry.verification}; ensure balanced attribution.")

        # Epistemic qualification check on rows citing ALLEGATION / INVESTIGATION / CHARGES_FILED
        for i, r in enumerate(rows):
            for cid in r.claim_ids:
                entry = ledger_entries.get(cid)
                if entry and entry.epistemic in {"ALLEGATION", "INVESTIGATION", "CHARGES_FILED"}:
                    lower_line = r.spoken_text.lower()
                    if not any(q in lower_line for q in QUALIFYING_WORDS):
                        errors.append(
                            f"Row {i+1} cites [{cid}] ({entry.epistemic}) without qualifying language "
                            f"(e.g., आरोप/जाँच/चार्जशीट/दावा)."
                        )

    # Check for uncited numerical/constitutional claims
    for i, r in enumerate(rows):
        if NUMBER_CLAIM_RE.search(r.spoken_text) and not r.claim_ids:
            errors.append(f"Row {i+1}: numerical/constitutional claim lacks [C#] evidence citation.")

    metrics = {
        "rows": len(rows),
        "total_words": total_words,
        "sentences": len(sentences),
        "hinglish_sentences": hinglish_count,
        "onscreen_cues": len(all_onscreen),
        "rehooks": rehook_count,
        "timeline_duration_sec": round(timeline_duration_sec, 1),
        "estimated_speech_sec": round(est_speech_sec, 1),
        "silent_visual_sec": round(silent_visual_sec, 1),
        "music_only_sec": round(music_only_sec, 1),
        "dramatic_pause_sec": round(dramatic_pause_sec, 1),
        "timeline_gap_sec": round(timeline_gap_sec, 1),
        "unaccounted_time_sec": round(unaccounted_time_sec, 1),
        "reference_wpm": reference_wpm,
        "actual_audio_sec": round(actual_audio_sec, 2) if actual_audio_sec is not None else None,
        "effective_wpm": round(effective_wpm, 1) if effective_wpm is not None else None,
        "cited_claims": len(set(cited_ids)),
    }

    return CheckResult(passed=(len(errors) == 0), errors=errors, warnings=warnings, metrics=metrics)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate LOKKHOJ Hindi/Hinglish scripts & evidence ledgers.")
    parser.add_argument("script", type=Path, help="Path to script markdown file")
    parser.add_argument("--ledger", type=Path, default=None, help="Path to evidence_ledger.md")
    parser.add_argument("--audio", "--audio-dir", dest="audio", type=Path, default=None, help="WAV file or directory of WAVs")
    parser.add_argument("--wpm", type=float, default=140.0, help="Reference WPM (default 140, adaptive)")
    parser.add_argument("--short", action="store_true", help="Validate as YouTube Short")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    res = check_script(args.script, ledger_path=args.ledger, audio_path=args.audio, reference_wpm=args.wpm, is_short=args.short)
    if args.json:
        print(json.dumps({"passed": res.passed, "errors": res.errors, "warnings": res.warnings, "metrics": res.metrics}, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if res.passed else "FAIL"
        print(f"[{status}] {args.script.name}")
        print(f"  Metrics: {json.dumps(res.metrics, ensure_ascii=False)}")
        for e in res.errors:
            print(f"  ERROR: {e}")
        for w in res.warnings:
            print(f"  WARN : {w}")
    return 0 if res.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
