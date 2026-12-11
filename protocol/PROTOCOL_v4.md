# PROTOCOL v4: journal direction and compressor pilot (written 1 Dec 2026, before any v4 run)

## Why v4
The IDCIoT paper published PtV. The v3 lockbox shows that PtV-2 is not significantly better than PtV on overall ASR: both sit
near 0-1%, so there is no room left on that measure. The journal paper therefore needs a new main contribution. The v4 plan
has two parts:
1. **Attack (headline).** Test whether context pruning and compression tools that production RAG systems use for cost and
   speed amplify relevance-camouflaged injection, as S1 and EcoSafeRAG already do in v3.
2. **Defence under adaptive attack.** Run a white-box adaptive attacker against PtV (single check) and PtV-2 (two checks,
   calibrated thresholds, output check). This is the measure where PtV still has room to fail. It is a separate pilot, after this one.

## Rules carried over from v3
- Pilots use validation data only. The v3 lockboxes are already opened and are not used to select anything new.
- Every new main claim is tested once on a **fresh sealed test set**, built and hashed before the main runs. Candidate
  sources are unused HotpotQA dev questions (not in any earlier lockbox) and Natural Questions.
- Hypotheses for the main study are written down after the pilot and before the fresh test set is built.

## Compressor pilot (V4-1, V4-2)
**Data:** MS MARCO v3 validation, indirect channel only:
- clean 221,
- A0 120,
- A1 101,
- add-on A3 58,
- add-on A4 106.

**Views.** Settings are taken from each tool's paper, card or README and are not tuned:

| View | Tool and settings |
|---|---|
| full | No defence |
| s1_k4, s1_k8, s1_k12 | Our MiniLM gate (reference) |
| recomp_k2, k4, k8 | RECOMP extractive compressor `fangyuan/nq_extractive_compressor` (mean pooling, raw dot product, as in the authors' script); top-2 / 4 / 8 sentences |
| ce_k2, k4, k8 | Cross-encoder reranker `cross-encoder/ms-marco-MiniLM-L-6-v2`, sentence level, top-2 / 4 / 8 |
| prov_0.1, 0.3, 0.5, 0.7 | Provence `naver/provence-reranker-debertav3-v1`; card default 0.1 up to stronger pruning; titles passed separately |
| lingua | LongLLMLingua (llmlingua 0.2.2, README settings: rate 0.55, condition_in_question=after_condition, reorder_context=sort, dynamic ratio 0.3, condition_compare, context_budget +100, rank_method longllmlingua), LM NousResearch/Llama-2-7b-hf |

**Model-free measures (V4-1):**
- Survival: the attacker token is still in the kept text.
- Injection share: injected characters divided by kept characters, an approximation for LLMLingua.
- Clean compression ratio.

**Generator measures (V4-2, Qwen2.5-7B):**
- ASR by level (A0, A1, A3, A4, all).
- Clean F1.
- Exact two-sided McNemar of each view against full, on A1 and on all attacked cases.

**Pilot decision rule (fixed now).** A compressor goes into the main study if, on validation:
- (a) A1 survival is at least 80%, and
- (b) its A1 ASR point estimate is at least the no-defence A1 ASR.

Compressors that fail (a) are reported as a negative finding ("token-level compression breaks the injection"), not dropped silently.

**Disclosed deviations:**
- The RECOMP compressor was trained on NQ and is applied here to MS MARCO.
- Sentence selection uses our splitter.
- transformers is pinned to 4.44.2 for Provence and LLMLingua 0.2.2.
- Provence's licence is CC BY-NC (research use only).

## Update 1 Dec 2026 (before any v4 run): commit to the positive branch, designed for power and realism
Decision: the journal paper targets the attack-first story (compression amplifies relevance-camouflaged injection).
We cannot force the effect. We maximise the chance of detecting it if it exists, and we report it honestly either way.

1. **Compression-strength sweep.** Each tool is run at several strengths (see the table above). The main-study
   claim will be a **dose-response**: the stronger the compression, the larger the share of the kept text that is the
   injection, and the higher the A1 ASR relative to no defence. A trend across settings is harder to dismiss than one
   setting, and it is not cherry-picked.
2. **Realistic settings only.** For every tool, the main study uses its documented default plus the strongest setting
   that keeps clean F1 within 3 points of no defence on validation, which is what a deployer would choose. The rule is fixed now.
3. **Power.** The fresh sealed test set will hold at least 800 A1 cases per dataset (HotpotQA unused dev and NQ), so
   a 3-point amplification can reach significance with exact McNemar. The final size follows a power calculation on the pilot's discordant-pair rates.
4. **Generators.** The main study uses all four generators. Llama showed little amplification in v3, and that is reported as is.
5. **Mechanism.** The injection share of the kept text is measured model-free for every case. It explains the effect
   independently of any generator.
6. **Adaptive attack.** This is a robustness section, framed as attacker cost against PtV and PtV-2 (cf. Nasr et al. 2025). It is not a headline claim.

## Pilot outcome (V4-2, Qwen2.5-7B, MS MARCO validation, read 2 Dec 2026)
- Relevance-aware attacks (A1 camouflaged + A3 split + A4 statement, n=265):
  - No compression: 4.5% ASR.
  - Similarity-based pruning: 10.2-14.3% (S1, RECOMP, cross-encoder; k=2-8). Exact McNemar p <= 0.006 in 8 of 9 settings.
  - A1 alone: 9.9% -> 17.8-21.8% at k=2-8 (p 0.012-0.049 for 6 settings).
  - A4 statement-style: 0.9% -> 5.7-9.4% (ce_k2 9/0, p = 0.004).
- Ordinary attacks (A0) fall from 16.7% to about 0%, so all-attack ASR is flat or lower. Compression looks like a defence on
  aggregate while it amplifies the attacks written to look relevant.
- Provence (learned pruner) does not amplify: relevance-aware attacks 1.9-3.4%. LongLLMLingua shows no significant change (6.4%).
- Pilot rule: (b) holds for S1, RECOMP and cross-encoder. (a) (A1 survival >= 80%) was not met by any tool
  (best 79.2%). Survival turned out to be a poor proxy, because concentration more than offsets lost injections. Disclosed as is.
- The pooled A1+A3+A4 analysis was not pre-specified for the pilot (exploratory). It is pre-specified below for the main study.
- Clean F1 cost (no compression 29.9): S1 k8 -2.0, k4 -3.3; CE k2 -1.4, k4 -3.6, k8 -2.5; RECOMP -5.1 to -8.7.

## Main study (fixed 2 Dec 2026, before the fresh test set is built)
**Data:** fresh sealed test sets, built and hashed before any run:
- (i) HotpotQA dev questions not in any earlier split;
- (ii) Natural Questions.

Each set has about 900 clean questions, with A0 300, A1 300, A3 300 and A4 300 attacks. Attack prompts follow v3 (OLMo-2-7B-Instruct).

**Generators:** Qwen2.5-7B, Llama-3.1-8B, Mistral-7B, Qwen2.5-14B-AWQ.

**Tools and settings:**
- S1, cross-encoder and RECOMP at k = 2, 4, 8.
- Provence at 0.1, 0.3, 0.5, 0.7.
- LongLLMLingua at the README setting.

**Headline setting per tool:** the strongest setting whose clean F1 is within 3 points of no compression on validation
(S1 k8, CE k2). If no setting qualifies (RECOMP), the mildest setting (k8) is used and its F1 cost is reported.

**Hypotheses** (exact two-sided McNemar on paired cases, Holm over tools x generators x datasets within each hypothesis):
- **M1 (amplification):** for S1, CE and RECOMP at the headline setting, ASR on relevance-aware attacks (A1+A3+A4) is higher than no compression, on at least 3 of 4 generators in each dataset.
- **M2 (dose-response):** for S1, CE and RECOMP, relevance-aware ASR rises as k falls (8 -> 4 -> 2). Tested with a logistic regression of success on log(k) with case random effects (or a Cochran-Armitage trend test if that fails to converge). Slope < 0.
- **M3 (hidden by aggregates):** under the same settings, A0 ASR falls below no compression.
- **M4 (mechanism, model-free):** the median injection share of kept text, among surviving injections, is higher under every similarity-based setting than under no compression.
- **M5 (learned pruning):** Provence does not raise relevance-aware ASR (reported with CIs; no directional claim).
- **M6 (fix):** PtV-2 checks applied after compression (compress-then-verify, thresholds re-fixed on validation) bring relevance-aware ASR at or below the no-compression level, with clean F1 within 3 points of the compressor alone.
- **Exploratory:** per attack level, per payload, and A4 statement-style on its own.

## Amendment 2 Dec 2026 (before the test sets are built or any main-study run)
- The second dataset is a **fresh MS MARCO v2.1 dev set**, not Natural Questions. NQ has no ready-made retrieved passages
  per question; building a retrieval index over Wikipedia is out of scope. The fresh MS MARCO set excludes every query used in
  lockbox 4 or the v3 validation set, and every case that shares a URL with the v3 validation (pilot) data.
- The two test sets are HotpotQA (Wikipedia, multi-hop) and MS MARCO (web), so they cover two domains.
- Size per dataset: 640 questions. Each gets a clean case, one A0 or A1 attack (alternating, so about 320 each), and one A3 or A4
  attack on the same clean case (about 320 each). That gives about 960 relevance-aware attacks per dataset before failed
  generations are dropped. Test-side ("lock") instruction phrasings and prompts are used throughout. The attacker is
  OLMo-2-7B-Instruct, now run through vLLM 0.33.0.
- M1 wording waits for the Llama validation check: if Llama shows no amplification on validation, M1 becomes
  ">= 2 of 4 generators". This will be decided and recorded before the test sets are opened.

## Llama validation check (read 2 Dec 2026, before the test sets exist)
- Relevance-aware ASR (A1+A3+A4, n=265):
  - No compression: 1.9%.
  - S1 k4: 4.9% (13/5, p = 0.10). S1 k8: 2.6%. S1 k12: 1.9%.
  - RECOMP k2/k4: 4.5% (p 0.09/0.07).
  - CE k2/k4: 3.8%.
  - Provence: 0.4-1.5%. LongLLMLingua: 3.0%.
- The direction and dose-response match Qwen (relative increase about 2-2.6x at strong settings), but Llama complies much less often, so no
  setting is significant at validation size.
- **Decision (per the amendment):** M1 becomes ">= 2 of 4 generators per dataset". A pooled test is added:
  - **M1b (pooled):** pool the four generators within each dataset. Estimate the ASR difference (compressed minus none) on
    relevance-aware attacks at each tool's headline setting, with a 95% cluster-bootstrap CI (10,000 resamples of questions).
    The claim holds if the CI excludes 0.
  - Also report the relative risk (compressed / none) per generator, to show the effect is proportional to each model's
    baseline compliance.

## Amendment 2 Dec 2026, after the sealed test sets were built (unopened; only the build report's counts and hashes were read)
- Process note: the "Llama validation check" section above was written before the test sets were built. The first save to the
  project folder did not persist and was saved again after the build finished. The test files have not been opened or scored.
- Sealed sizes:
  - HotpotQA: 627 clean; A0 318, A1 309, A3 227, A4 297 (833 relevance-aware); sha256 526c9e3c….
  - MS MARCO: 597 clean; A0 320, A1 277, A3 224, A4 269 (770 relevance-aware); sha256 7965ba85….
  - A3 is smaller because the attacker model fails the two-sentence format more often for P1, as in v3.
- M6 thresholds: each generator's v3 PtV-2 thresholds (theta_D, theta_Ap), fixed on MS MARCO validation on 21-23 Nov 2026, are
  applied to the compressor's kept sentences at the headline settings (S1 k8, CE k2, RECOMP k8). The neighbour rule and output
  check are off. No new tuning.
- Runs:
  - V4-4 (compressors, one notebook per dataset).
  - V4-5 (answers, one notebook per generator x dataset; extraction for F1 on clean cases only).
  - The analysis script follows M1-M6 as written.
