# Benchmark & Evaluation Results (`v1.0.0`, 2026-12-16)

---

## Test 1 — Instagram Reel (`LOKKHOJ_FIRST_10_REELS` / `ER_01_RAHUL_GANDHI`, `40.00s`)
- **Audit Findings:**
  - *Strengths:* `40.00s` fits well inside Meta's **`<= 3 minutes`** unconnected Reels eligibility (`[OFFICIAL FACT]`); clear series alignment (*The Election Record*); 4:5 cover check already planned.
  - *Weaknesses / Risks:* Under Meta's **Nov 2026 India Political Content Control** (`[OFFICIAL FACT]`), unconnected political Reels face user opt-outs, and publishing 2 Reels/day across 5 days without separating *non-follower reach* vs. *follower reach* risks burying saves/DM-sends behind vanity views. Also, `ANALYTICS_TRACKER.md` lacks explicit `confounders` and `saves / sends` separation.
- **Improved Instagram Publishing Package:**
  - *Cover Headline (4:5 safe):* `ELECTION RECORD: 2004–2024` / Subhead: `Verified Affidavit & Parliament Data`
  - *Primary Caption:* *"Four Lok Sabha terms, shifting constituencies, and what official Election Commission affidavits actually record. Watch the verified timeline—and save this for fact-checking election debates. Which metric matters most when judging an MP's record: attendance, bills, or constituency outcomes?"*
  - *Hashtags (4):* `#IndianPolitics #LokSabha #ElectionRecord #LOKKHOJ`
  - *KPI Focus:* Optimize for **DM Sends, Saves, Profile Visits, Follows** (`[WORKING HYPOTHESIS]`).

---

## Test 2 — YouTube Short (`LOKKHOJ_DELIMITATION_SHORT_2026`, `47.432s`)
- **Measured QC Audit (`qc_out/report.md`):**
  - `1080×1920, 30fps, 47.432s`, `6` cuts (`1.26 cuts/10s`), **9 MAJOR `FROZEN_PICTURE` / `LONG_HOLD` flags** (`6.0s–9.0s` motionless holds), `-19.4 LUFS` loudness (quiet vs. `-14 LUFS`), and `0.8s` audio fade-out.
- **Diagnosis (`[OFFICIAL FACT]` + `[RESEARCH-BACKED FINDING]`):**
  - Long `6–9s` frozen frames trigger immediate `Swiped Away` drops (`answer/11914225`) and violate multimodal visual freshness (`MicroLens`).
  - `0.8s` fade-out signals closure early rather than encouraging replays.
- **Improved YouTube Shorts Package & Fix Plan:**
  - *Visual/Audio Fixes:* Break every `6–9s` hold with `2.5–3.5s` progressive map/seat-count animations; normalize audio to `-14 LUFS`; trim `0.8s` tail fade.
  - *Selected Title (`54 chars`):* `543 to 816? How Delimitation Could Change India's Map`
  - *Description:* `How Article 82 and the post-2026 census freeze affect Lok Sabha seat allocation across Indian states. Verified constitutional provisions explained.`
  - *Tags (spelling/bilingual only):* `Delimitation 2026, Lok Sabha seats, परिसीमन`
  - *Hashtags:* `#Delimitation #IndianConstitution #Shorts`

---

## Test 3 — YouTube Long-Form Documentary (`LOKKHOJ_EP01_SAMRAT_CHAUDHARY`)
- **Measured Audit (`approved_script_clean.json`):**
  - *Strengths:* Strong evidence-backed cold-open quote (`3 Nov 2026` Delhi remark with full-context verification) + clean CMO/PIB primary citations + fair non-fabricated visual cues.
  - *Weaknesses / Risks:* Prologue begins at **`00:48`**, meaning `00:00–00:48` must be checked to ensure zero slow title-card throat-clearing that causes a 30s retention cliff; `S01-L05` (*"आज हम... अलग-अलग रखकर देखेंगे"*) borders on mild metadiscourse.
- **Improved YouTube Long-Form Strategy:**
  - *Title Option (Search + Accountability):* `Samrat Chaudhary: Political Rise, Affidavits & Bihar's 2026 Record | LOKKHOJ`
  - *Thumbnail Concept:* Clean split portrait + `CMO / COURT RECORD` file tab (`3 words` max, no red outrage arrows).
  - *Key Moments Chapters (`Google Search Video SEO`):* `00:00 Prologue — The 2026 Remark`, `02:15 Chapter 1 — Munger Roots`, etc. (verified from final render timestamps).
  - *Related Video Bridge:* Link Bihar governance / legislative accountability explainer on End Screen (`answer/16533387`).

---

## Test 4 — Research Accuracy Check
- **Tags:** Confirmed `"Not important"` (spelling aids only, `answer/141805` `[OFFICIAL FACT]`).
- **Upload Time:** Confirmed no long-term performance effect (`answer/16533387` `[OFFICIAL FACT]`).
- **Instagram Reels Length:** Confirmed `<= 3 minutes` eligibility for unconnected recommendations (`creators.instagram.com/faq` `[OFFICIAL FACT]`).
- **Academic vs. Production:** Covington (2016) Two-Stage + Zhao (2019) MMoE + Meta Explore Two-Tower (`[RESEARCH-BACKED FINDING]`) explain retrieval/multi-task ranking architecture, while exact live weights remain proprietary. **Result: PASS.**

---

## Test 5 — Standalone Portability Check
- Executed automated Python link + absolute-path + secret scan (see final verification run): `0` broken relative links in `SKILL.md`, `0` hardcoded `C:\Users` / `/Users` paths inside `lokkhoj-social-media-intelligence-growth/`, `0` secrets, `0` PDFs. **Result: PASS.**
