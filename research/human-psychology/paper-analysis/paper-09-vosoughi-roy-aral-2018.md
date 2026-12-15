# Paper 9 Analysis — The Spread of True and False News Online

- **Title:** The spread of true and false news online
- **Authors:** Soroush Vosoughi, Deb Roy, and Sinan Aral
- **Publication Year:** 2018
- **Journal:** *Science*, Vol. 359, No. 6380, pp. 1146–1151 (+ Supplementary Materials S1–S10)
- **DOI / Official / Repository Links:**
  - Publisher DOI: https://doi.org/10.1126/science.aap9559
  - PubMed Record: https://pubmed.ncbi.nlm.nih.gov/29590045/
- **Full-Text Source Verified:** Author-distributed combined Science main report + full Supplementary Materials PDF (`static1.squarespace.com`, extracted to `s126_1.txt`).
- **Evidence Classification:** Large-scale observational / computational network-diffusion study analyzing Twitter historical archive data from 2006 to 2017.

## 1. Research Question
Do verified true and verified false news stories (rumor cascades) diffuse differently online in reach, speed, depth, and structural virality—and if falsehood spreads differently, is that difference explained by bots, account influence/network structure, or human behavioral responses (novelty and emotion)?

## 2. Methodology
- **Dataset (2006–2017 Twitter Historical Archive):**
  - Identified English-language rumor cascades via replies linking to **six independent fact-checking organizations** (`snopes.com`, `politifact.com`, `factcheck.org`, `truthorfiction.com`, `hoax-slayer.com`, `urbanlegends.about.com`), normalized to true, false, or mixed verdicts (95%–98% inter-organization agreement on true/false).
  - Canonicalized identical URLs, images (reverse image search + OCR), and text, then reconstructed true retweet paths using **time-inferred diffusion** over follower graphs.
  - Final main corpus (earliest cascades Oct 2008 – Dec 2016): **126,285 rumor cascades** (exact Supplementary Table S3/S4 count: 82,605 false, 24,409 true, 19,287 mixed — ~126,300 across ~2,448 rumors; note text rounds to "~126,000 cascades") spread by **3,092,984 unique users** more than 4.5 million times across 7 topics (Politics largest with 44,095 cascades: 27,600 false, 9,520 true, 6,975 mixed).
- **Robustness Checks:**
  1. Independent human-annotated sample of **13,240 cascades** from 2016 *not* checked by the 6 sites (3 undergrads, 90% agreement, Fleiss' *kappa* = 0.88).
  2. Bot removal via two independent algorithms (`BotOrNot` / Varol et al., removing ~13.2% bot accounts) with and without bot-started cascades.
- **Human-Judgment Correlates:**
  - **Novelty:** Sampled ~5,000 propagators and ~25,000 prior tweets seen in the preceding 60 days; built a 200-topic LDA model on 10M tweets and measured **information uniqueness**, **Kullback-Leibler (KL) divergence**, and **Bhattacharyya distance**.
  - **Emotional Replies:** Classified reply words/hashtags using the NRC Plutchik emotion lexicon (8 emotions: anger, fear, anticipation, trust, surprise, sadness, joy, disgust).

## 3. Main Findings
1. **Falsehood Spreads Farther, Faster, Deeper, and More Broadly Than Truth:**
   - Across all 7 categories, false cascades reached greater depth, size, max breadth, and **structural virality** (peer-to-peer branching rather than single broadcast).
   - Truth rarely diffused past 1,000 people; the top 1% of false cascades routinely reached **1,000–100,000 people**.
   - Falsehood took **~1/6th the time** of truth to reach 1,500 people and **~1/20th the time** to reach depth 10 (reaching depth 19 nearly 10x faster than truth reached depth 10, a depth truth never exceeded).
   - False political news had larger, deeper, faster, and more viral cascades than all other false-news categories (reaching 20,000 people nearly 3x faster than other false topics reached 10,000).
2. **Humans—Not Bots or Influencer Advantages—Drive the Gap:**
   - False-news spreaders actually had **significantly fewer followers**, followed fewer people, were less active, were verified less often, and had younger accounts than true-news spreaders—falsehood spread faster *despite* weaker user status.
   - Controlling for user traits and verification, falsehoods were **70% more likely to be retweeted** than truths.
   - Bots accelerated true and false news at **roughly equal rates**; removing all bots (and bot-started cascades) left every main finding unchanged.
3. **Novelty & High-Arousal Reactions Explain Sharing Behavior:**
   - False tweets were significantly **more novel** than true tweets across all 3 information-theoretic distances relative to what users read in the prior 60 days (K-S tests: uniqueness 0.457, KL 0.433, Bhattacharyya 0.415, all *p* ~ 0).
   - Replies to false news expressed significantly more **surprise** (K-S = 0.205) and **disgust** (K-S = 0.102) [main text also mentions fear in abstract/Fig 4 comparison], whereas replies to true news expressed more **sadness**, **anticipation**, **joy**, and **trust**.

## 4. Limitations & Methodological Caveats
- **Single Platform & Era Bias:** Analyzes **English-language public Twitter retweets (2008–2016)** during pre-2017 algorithmic/moderation regimes; cannot directly describe WhatsApp dark-social sharing, YouTube/Instagram algorithmic feeds, or non-English Indian regional media ecosystems.
- **Observational Selection & Correlational Nature:** Main sample focuses on claims controversial enough to be fact-checked (though partially mitigated by the 13,240-cascade non-fact-checked robustness check, which still required detectable footprint). As the authors explicitly note, observational tweet logs **cannot establish strict causal proof** that novelty *causes* retweets without randomized lab/field experiments.
- **Definition of "News":** Uses a broad assertion-based definition (any verifiable claim, including urban legends and viral rumors) rather than strictly institutional journalism.

## 5. Practical Applications for LOKKHOJ & Ethical Content Strategy
- **Do Not Chase Virality by Manufacturing Surprise/Disgust:** This paper proves *why* sensational, fear/disgust-provoking, distorted claims naturally win algorithmic attention economies—and warns why evidence-led creators must resist sensationalizing or overclaiming simply to mimic viral velocity.
- **Ethical Positive Novelty:** Truthful explainers *can* ethically leverage **genuine epistemic novelty** (e.g., surfacing overlooked primary CAG findings, counterintuitive economic trade-offs, or clear institutional mechanics—aligned with Loewenstein's Curiosity Gap) paired with replies that cultivate **trust and anticipation**, never disgust or fabricated alarm.
- **Anticipate Faster Myth Spread in Political Topics:** Because false political claims spread fastest and deepest, non-partisan civic explainers need clearer thumbnails/openers and timely context—knowing myths travel faster through peer-to-peer WhatsApp/X chains than dry corrections.
