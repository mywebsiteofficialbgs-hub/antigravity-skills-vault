# LOKKHOJ Evidence & Editorial Standards

*(LOKKHOJ-native standard; no upstream equivalent)*

## 1. Core Investigative Mandate
1. **Research before scriptwriting:** Never draft narration until `research_brief.md` and `evidence_ledger.md` exist and every key claim is logged.
2. **Zero invented data:** Never fabricate statistics, quotes, dates, poll numbers, or constitutional articles.
3. **Balanced & fair:** Present the strongest verified counterargument, official government/party response, or institutional context where a policy or action is contested.

## 2. Strict Claim-to-Evidence Mapping
Every important factual claim in a script MUST carry an inline claim ID (e.g., `[C1]`, `[C2]`) that maps to a row in `evidence_ledger.md` containing:
- **Claim ID** (`C1`, `C2`, ...)
- **Claim Summary** (exact factual assertion made in the script)
- **Epistemic Status** (see Section 3 below)
- **Source URL** (primary source preferred: `eci.gov.in`, `sansad.in`, `supremecourtofindia.nic.in`, `pib.gov.in`, `cag.gov.in`, `myneta.info`, official gazettes, or named reputable investigative reporting)
- **Source Date** (`YYYY-MM-DD`)
- **Excerpt / Timestamp / Page Ref** (exact quote, table figure, or video timestamp)
- **Verification Status** (`VERIFIED`, `CORROBORATED`, `SINGLE_SOURCE`, `DISPUTED`, `UNVERIFIED`)

`scripts/lokkhoj_script_check.py` enforces this mapping and flags any `[C#]` missing from the ledger, any `UNVERIFIED` claim, or any numerical/statistical claim lacking a citation.

## 3. Mandatory Epistemic Distinctions
In Indian political and legal reporting, **never conflate** stages of accountability. Scripts must use exact Hindi/English phrasing matching the stage:

| Epistemic Label | Meaning | Required Hindi/English Framing |
|---|---|---|
| `ALLEGATION` | Claim by opposition, petitioner, whistleblower, or media without formal finding | "आरोप है कि…" / "याचिका में दावा किया गया है…" (Never state as established fact) |
| `INVESTIGATION` | Active inquiry by CBI, ED, ECI, SIT, parliamentary committee, or CAG audit in progress | "जाँच चल रही है…" / "ऑडिट में शुरुआती सवाल उठे…" |
| `CHARGES_FILED` | FIR, chargesheet, or formal show-cause notice filed; not yet proven in court | "चार्जशीट में आरोप तय किए गए हैं…" / "आरोपपत्र के अनुसार…" |
| `COURT_OBSERVATION` | Oral remark, interim order, or prima facie observation during hearings (not a final verdict) | "सुनवाई के दौरान अदालत ने मौखिक टिप्पणी की…" (Clarify it is not a final judgment) |
| `FINAL_JUDGMENT` | Binding verdict by Supreme Court, High Court, Tribunal, or ECI final order | "अंतिम फैसले में अदालत ने स्पष्ट किया…" |
| `OFFICIAL_RECORD` | Published statutory text, Gazette notification, ECI data, Census/CAG report, or Lok Sabha answer | "आधिकारिक आंकड़ों के अनुसार…" / "संविधान के अनुच्छेद X के तहत…" |
