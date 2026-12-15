# Contributing

1. **Preserve Evidence Tiers:** Every recommendation must be marked `[OFFICIAL FACT]`, `[RESEARCH-BACKED FINDING]`, or `[WORKING HYPOTHESIS]`.
2. **Verify Official Sources First:** Check primary Google, YouTube, Meta, or arXiv/publisher URLs before updating platform behavior claims; preserve dated historical notes in `references/platform-updates.md` when retiring old rules.
3. **Keep Portability Intact:** Never hardcode machine-specific paths (`C:\Users\...`), credentials, private channel cookies, or copyrighted book PDFs.
4. **Test Before Release:** Re-run the 5 checks in `evaluations/test-cases.md` after modifying workflows or templates.
