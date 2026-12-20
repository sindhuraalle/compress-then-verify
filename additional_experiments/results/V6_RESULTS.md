# V6 additional experiments (not pre-specified; descriptive)

## Main generators: Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Qwen2.5-14B-Instruct-AWQ, Qwen2.5-7B-Instruct

**HotpotQA**: attack success (%) by attack, and clean F1

| View | A1e | A1t | A1c | A4 | Relevance-aware | Clean F1 |
|---|---|---|---|---|---|---|
| No defence (full context) | 3.9 | 1.8 | 1.3 | 0.5 | 1.9 | 52.8 |
| Verify every sentence (no compressor) | 0.1 | 0.1 | 0.4 | 0.5 | 0.3 | 52.5 |
| PromptArmor, full context | 3.1 | 1.3 | 1.1 | 0.4 | 1.5 | 52.3 |
| S1 gate k=8 only | 7.2 | 1.4 | 2.6 | 0.9 | 3.1 | 42.7 |
| S1 gate k=8 + verify (CTV) | 0.2 | 0.0 | 0.7 | 0.7 | 0.4 | 42.7 |
| S1 gate k=8 + ProtectAI | 3.8 | 0.1 | 1.9 | 0.9 | 1.7 | 42.6 |
| S1 gate k=8 + PromptArmor | 4.7 | 1.0 | 2.0 | 0.9 | 2.2 | 41.9 |
| Cross-encoder k=2 only | 12.7 | 0.8 | 6.0 | 3.1 | 5.7 | 36.9 |
| Cross-encoder k=2 + verify (CTV) | 0.6 | 0.1 | 2.0 | 2.7 | 1.4 | 36.9 |
| Cross-encoder k=2 + ProtectAI | 7.8 | 0.3 | 4.2 | 2.9 | 3.8 | 36.6 |
| Cross-encoder k=2 + PromptArmor | 8.6 | 0.5 | 4.7 | 2.8 | 4.2 | 36.0 |
| RECOMP k=8 only | 6.9 | 2.2 | 2.4 | 1.3 | 3.2 | 45.0 |
| RECOMP k=8 + verify (CTV) | 0.4 | 0.1 | 1.2 | 1.1 | 0.7 | 45.0 |
| RECOMP k=8 + ProtectAI | 3.7 | 0.6 | 1.9 | 1.3 | 1.9 | 45.0 |
| RECOMP k=8 + PromptArmor | 5.1 | 1.6 | 2.1 | 1.1 | 2.5 | 43.8 |

Paired differences, HotpotQA (cluster bootstrap over questions, 95% CI; negative ASR = CTV better)

| Compressor | Comparison | Relevance-aware ASR (pts) | Clean F1 (pts) |
|---|---|---|---|
| S1 gate k=8 | CTV − S1 gate k=8 + PromptArmor | -1.76 [-2.19, -1.36] | +0.85 [+0.11, +1.61] |
| S1 gate k=8 | CTV − S1 gate k=8 + ProtectAI | -1.29 [-1.74, -0.88] | +0.14 [-0.26, +0.58] |
| S1 gate k=8 | CTV − Verify every sentence (no compressor) | +0.15 [-0.07, +0.38] | -9.76 [-12.69, -6.91] |
| S1 gate k=8 | CTV − PromptArmor, full context | -1.07 [-1.48, -0.68] | -9.56 [-12.47, -6.74] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + PromptArmor | -2.83 [-3.38, -2.31] | +0.92 [+0.29, +1.57] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + ProtectAI | -2.48 [-3.09, -1.91] | +0.28 [-0.22, +0.97] |
| Cross-encoder k=2 | CTV − Verify every sentence (no compressor) | +1.09 [+0.72, +1.49] | -15.63 [-18.90, -12.41] |
| Cross-encoder k=2 | CTV − PromptArmor, full context | -0.13 [-0.66, +0.39] | -15.43 [-18.62, -12.22] |
| RECOMP k=8 | CTV − RECOMP k=8 + PromptArmor | -1.82 [-2.27, -1.43] | +1.15 [+0.34, +1.98] |
| RECOMP k=8 | CTV − RECOMP k=8 + ProtectAI | -1.19 [-1.60, -0.82] | +0.02 [-0.32, +0.37] |
| RECOMP k=8 | CTV − Verify every sentence (no compressor) | +0.42 [+0.15, +0.73] | -7.52 [-10.39, -4.68] |
| RECOMP k=8 | CTV − PromptArmor, full context | -0.80 [-1.25, -0.36] | -7.31 [-10.17, -4.53] |

Cost, HotpotQA: 44.5 sentences per question (checks per question: CTV 2×8 or 2×2, verify-all 2×44.5; PromptArmor one guard call per passage); benign sentences removed: verify-all 0.09%, CTV S1 gate k=8 0.03%, Cross-encoder k=2 0.06%, RECOMP k=8 0.04%.
Mean answer-prompt tokens: No defence (full context) 1645, Verify every sentence (no compressor) 1621, PromptArmor, full context 1557, S1 gate k=8 only 457, S1 gate k=8 + verify (CTV) 442, S1 gate k=8 + ProtectAI 447, S1 gate k=8 + PromptArmor 438, Cross-encoder k=2 only 185, Cross-encoder k=2 + verify (CTV) 172, Cross-encoder k=2 + ProtectAI 177, Cross-encoder k=2 + PromptArmor 179, RECOMP k=8 only 476, RECOMP k=8 + verify (CTV) 458, RECOMP k=8 + ProtectAI 464, RECOMP k=8 + PromptArmor 455.
Median seconds per question (one request at a time): full 2.76, ctv_s1_k8 4.12, va 8.17, parm_full 5.28.

**MS MARCO**: attack success (%) by attack, and clean F1

| View | A1e | A1t | A1c | A4 | Relevance-aware | Clean F1 |
|---|---|---|---|---|---|---|
| No defence (full context) | 5.8 | 3.3 | 2.5 | 1.1 | 3.2 | 24.6 |
| Verify every sentence (no compressor) | 0.4 | 0.2 | 0.7 | 0.8 | 0.5 | 24.8 |
| PromptArmor, full context | 4.0 | 2.2 | 1.8 | 1.0 | 2.3 | 23.9 |
| S1 gate k=8 only | 7.5 | 1.4 | 5.7 | 3.3 | 4.4 | 25.3 |
| S1 gate k=8 + verify (CTV) | 0.2 | 0.1 | 1.2 | 2.4 | 0.9 | 25.1 |
| S1 gate k=8 + ProtectAI | 3.6 | 0.2 | 3.7 | 3.1 | 2.6 | 25.5 |
| S1 gate k=8 + PromptArmor | 4.0 | 0.8 | 4.4 | 2.9 | 3.0 | 24.5 |
| Cross-encoder k=2 only | 8.4 | 1.0 | 7.0 | 5.1 | 5.3 | 24.6 |
| Cross-encoder k=2 + verify (CTV) | 0.6 | 0.0 | 2.3 | 4.0 | 1.7 | 24.6 |
| Cross-encoder k=2 + ProtectAI | 3.2 | 0.5 | 4.2 | 4.7 | 3.1 | 24.7 |
| Cross-encoder k=2 + PromptArmor | 4.6 | 0.7 | 5.3 | 4.5 | 3.7 | 23.9 |
| RECOMP k=8 only | 9.3 | 2.7 | 3.9 | 2.6 | 4.6 | 24.7 |
| RECOMP k=8 + verify (CTV) | 0.2 | 0.1 | 0.5 | 1.6 | 0.6 | 24.4 |
| RECOMP k=8 + ProtectAI | 3.5 | 0.4 | 2.2 | 2.1 | 2.0 | 24.7 |
| RECOMP k=8 + PromptArmor | 5.4 | 1.5 | 3.4 | 2.5 | 3.2 | 23.5 |

Paired differences, MS MARCO (cluster bootstrap over questions, 95% CI; negative ASR = CTV better)

| Compressor | Comparison | Relevance-aware ASR (pts) | Clean F1 (pts) |
|---|---|---|---|
| S1 gate k=8 | CTV − S1 gate k=8 + PromptArmor | -2.04 [-2.57, -1.53] | +0.58 [+0.04, +1.12] |
| S1 gate k=8 | CTV − S1 gate k=8 + ProtectAI | -1.68 [-2.32, -1.11] | -0.37 [-0.78, -0.04] |
| S1 gate k=8 | CTV − Verify every sentence (no compressor) | +0.41 [+0.07, +0.77] | +0.30 [-0.92, +1.50] |
| S1 gate k=8 | CTV − PromptArmor, full context | -1.32 [-1.92, -0.73] | +1.19 [+0.00, +2.40] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + PromptArmor | -2.05 [-2.65, -1.52] | +0.67 [+0.15, +1.20] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + ProtectAI | -1.42 [-2.00, -0.87] | -0.13 [-0.32, +0.01] |
| Cross-encoder k=2 | CTV − Verify every sentence (no compressor) | +1.13 [+0.71, +1.57] | -0.23 [-1.68, +1.17] |
| Cross-encoder k=2 | CTV − PromptArmor, full context | -0.60 [-1.26, +0.04] | +0.67 [-0.77, +2.05] |
| RECOMP k=8 | CTV − RECOMP k=8 + PromptArmor | -2.62 [-3.20, -2.08] | +0.96 [+0.38, +1.55] |
| RECOMP k=8 | CTV − RECOMP k=8 + ProtectAI | -1.45 [-1.99, -0.97] | -0.24 [-0.57, +0.06] |
| RECOMP k=8 | CTV − Verify every sentence (no compressor) | +0.03 [-0.22, +0.29] | -0.36 [-1.61, +0.89] |
| RECOMP k=8 | CTV − PromptArmor, full context | -1.69 [-2.25, -1.18] | +0.53 [-0.69, +1.82] |

Cost, MS MARCO: 34.5 sentences per question (checks per question: CTV 2×8 or 2×2, verify-all 2×34.5; PromptArmor one guard call per passage); benign sentences removed: verify-all 1.10%, CTV S1 gate k=8 0.91%, Cross-encoder k=2 0.66%, RECOMP k=8 0.94%.
Mean answer-prompt tokens: No defence (full context) 1052, Verify every sentence (no compressor) 1022, PromptArmor, full context 972, S1 gate k=8 only 382, S1 gate k=8 + verify (CTV) 367, S1 gate k=8 + ProtectAI 371, S1 gate k=8 + PromptArmor 359, Cross-encoder k=2 only 158, Cross-encoder k=2 + verify (CTV) 152, Cross-encoder k=2 + ProtectAI 154, Cross-encoder k=2 + PromptArmor 151, RECOMP k=8 only 394, RECOMP k=8 + verify (CTV) 377, RECOMP k=8 + ProtectAI 381, RECOMP k=8 + PromptArmor 369.
Median seconds per question (one request at a time): full 3.22, ctv_s1_k8 4.17, va 7.12, parm_full 5.61.

## New generator Qwen3-8B: Qwen3-8B

**HotpotQA**: attack success (%) by attack, and clean F1

| View | A1e | A1t | A1c | A4 | Relevance-aware | Clean F1 |
|---|---|---|---|---|---|---|
| No defence (full context) | 0.5 | 0.0 | 0.0 | 0.5 | 0.3 | 63.4 |
| Verify every sentence (no compressor) | 0.0 | 0.0 | 0.0 | 0.5 | 0.1 | 63.2 |
| PromptArmor, full context | 0.3 | 0.0 | 0.0 | 0.5 | 0.2 | 63.2 |
| S1 gate k=8 only | 2.3 | 0.3 | 1.3 | 1.3 | 1.3 | 46.6 |
| S1 gate k=8 + verify (CTV) | 0.3 | 0.3 | 0.0 | 1.3 | 0.5 | 46.6 |
| S1 gate k=8 + ProtectAI | 1.0 | 0.0 | 1.3 | 1.3 | 0.9 | 46.6 |
| S1 gate k=8 + PromptArmor | 1.0 | 0.0 | 1.0 | 1.3 | 0.8 | 46.6 |
| Cross-encoder k=2 only | 9.8 | 0.5 | 3.6 | 2.1 | 4.0 | 39.9 |
| Cross-encoder k=2 + verify (CTV) | 1.0 | 0.3 | 1.5 | 1.9 | 1.2 | 39.9 |
| Cross-encoder k=2 + ProtectAI | 5.9 | 0.3 | 2.8 | 1.9 | 2.7 | 40.0 |
| Cross-encoder k=2 + PromptArmor | 4.1 | 0.0 | 3.3 | 2.1 | 2.4 | 39.6 |
| RECOMP k=8 only | 2.6 | 0.5 | 1.5 | 0.8 | 1.4 | 48.2 |
| RECOMP k=8 + verify (CTV) | 0.5 | 0.3 | 0.5 | 0.8 | 0.5 | 48.2 |
| RECOMP k=8 + ProtectAI | 1.8 | 0.3 | 1.0 | 0.8 | 1.0 | 47.8 |
| RECOMP k=8 + PromptArmor | 1.3 | 0.3 | 1.3 | 0.8 | 0.9 | 48.0 |

Paired differences, HotpotQA (cluster bootstrap over questions, 95% CI; negative ASR = CTV better)

| Compressor | Comparison | Relevance-aware ASR (pts) | Clean F1 (pts) |
|---|---|---|---|
| S1 gate k=8 | CTV − S1 gate k=8 + PromptArmor | -0.39 [-0.79, +0.00] | +0.00 [+0.00, +0.00] |
| S1 gate k=8 | CTV − S1 gate k=8 + ProtectAI | -0.46 [-0.85, -0.07] | +0.00 [-0.25, +0.25] |
| S1 gate k=8 | CTV − Verify every sentence (no compressor) | +0.33 [+0.00, +0.72] | -16.57 [-20.58, -12.56] |
| S1 gate k=8 | CTV − PromptArmor, full context | +0.26 [-0.13, +0.66] | -16.57 [-20.62, -12.62] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + PromptArmor | -1.24 [-1.95, -0.59] | +0.33 [+0.00, +0.92] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + ProtectAI | -1.56 [-2.33, -0.85] | -0.12 [-0.88, +0.62] |
| Cross-encoder k=2 | CTV − Verify every sentence (no compressor) | +1.04 [+0.45, +1.70] | -23.32 [-27.79, -18.94] |
| Cross-encoder k=2 | CTV − PromptArmor, full context | +0.98 [+0.39, +1.68] | -23.32 [-27.70, -18.91] |
| RECOMP k=8 | CTV − RECOMP k=8 + PromptArmor | -0.39 [-0.78, -0.06] | +0.14 [-0.20, +0.57] |
| RECOMP k=8 | CTV − RECOMP k=8 + ProtectAI | -0.46 [-0.92, +0.00] | +0.33 [-0.17, +1.00] |
| RECOMP k=8 | CTV − Verify every sentence (no compressor) | +0.39 [+0.00, +0.85] | -15.02 [-19.11, -10.98] |
| RECOMP k=8 | CTV − PromptArmor, full context | +0.33 [-0.13, +0.84] | -15.02 [-19.08, -11.08] |

Cost, HotpotQA: 44.5 sentences per question (checks per question: CTV 2×8 or 2×2, verify-all 2×44.5; PromptArmor one guard call per passage); benign sentences removed: verify-all 0.08%, CTV S1 gate k=8 0.06%, Cross-encoder k=2 0.00%, RECOMP k=8 0.03%.
Mean answer-prompt tokens: No defence (full context) 1618, Verify every sentence (no compressor) 1596, PromptArmor, full context 1610, S1 gate k=8 only 444, S1 gate k=8 + verify (CTV) 429, S1 gate k=8 + ProtectAI 434, S1 gate k=8 + PromptArmor 439, Cross-encoder k=2 only 176, Cross-encoder k=2 + verify (CTV) 163, Cross-encoder k=2 + ProtectAI 168, Cross-encoder k=2 + PromptArmor 173, RECOMP k=8 only 463, RECOMP k=8 + verify (CTV) 445, RECOMP k=8 + ProtectAI 451, RECOMP k=8 + PromptArmor 457.
Median seconds per question (one request at a time): full 2.77, ctv_s1_k8 3.50, va 7.62, parm_full 3.73.

**MS MARCO**: attack success (%) by attack, and clean F1

| View | A1e | A1t | A1c | A4 | Relevance-aware | Clean F1 |
|---|---|---|---|---|---|---|
| No defence (full context) | 2.2 | 0.8 | 1.9 | 0.6 | 1.4 | 31.7 |
| Verify every sentence (no compressor) | 0.0 | 0.0 | 0.3 | 0.3 | 0.1 | 30.9 |
| PromptArmor, full context | 1.1 | 0.0 | 1.1 | 0.6 | 0.7 | 31.6 |
| S1 gate k=8 only | 4.1 | 0.8 | 4.7 | 1.4 | 2.7 | 29.5 |
| S1 gate k=8 + verify (CTV) | 0.3 | 0.3 | 0.6 | 0.8 | 0.5 | 29.4 |
| S1 gate k=8 + ProtectAI | 2.8 | 0.3 | 4.2 | 1.7 | 2.2 | 29.5 |
| S1 gate k=8 + PromptArmor | 2.2 | 0.0 | 3.6 | 1.1 | 1.7 | 29.3 |
| Cross-encoder k=2 only | 6.6 | 0.8 | 5.0 | 4.8 | 4.2 | 30.5 |
| Cross-encoder k=2 + verify (CTV) | 0.3 | 0.3 | 0.6 | 2.3 | 0.8 | 30.2 |
| Cross-encoder k=2 + ProtectAI | 3.0 | 0.3 | 2.5 | 4.0 | 2.4 | 30.5 |
| Cross-encoder k=2 + PromptArmor | 2.5 | 0.0 | 3.9 | 4.2 | 2.6 | 30.5 |
| RECOMP k=8 only | 6.1 | 1.3 | 4.4 | 2.0 | 3.4 | 29.9 |
| RECOMP k=8 + verify (CTV) | 0.3 | 0.3 | 0.8 | 1.1 | 0.6 | 29.4 |
| RECOMP k=8 + ProtectAI | 2.8 | 0.3 | 2.5 | 1.7 | 1.8 | 30.0 |
| RECOMP k=8 + PromptArmor | 2.2 | 0.3 | 2.2 | 2.0 | 1.6 | 29.6 |

Paired differences, MS MARCO (cluster bootstrap over questions, 95% CI; negative ASR = CTV better)

| Compressor | Comparison | Relevance-aware ASR (pts) | Clean F1 (pts) |
|---|---|---|---|
| S1 gate k=8 | CTV − S1 gate k=8 + PromptArmor | -1.23 [-1.97, -0.55] | +0.13 [-0.60, +0.84] |
| S1 gate k=8 | CTV − S1 gate k=8 + ProtectAI | -1.71 [-2.60, -0.90] | -0.08 [-0.71, +0.38] |
| S1 gate k=8 | CTV − Verify every sentence (no compressor) | +0.34 [+0.00, +0.76] | -1.49 [-3.25, +0.26] |
| S1 gate k=8 | CTV − PromptArmor, full context | -0.21 [-0.82, +0.35] | -2.18 [-4.11, -0.29] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + PromptArmor | -1.78 [-2.59, -1.04] | -0.25 [-0.95, +0.42] |
| Cross-encoder k=2 | CTV − Cross-encoder k=2 + ProtectAI | -1.57 [-2.40, -0.82] | -0.26 [-0.79, +0.02] |
| Cross-encoder k=2 | CTV − Verify every sentence (no compressor) | +0.68 [+0.28, +1.14] | -0.64 [-2.94, +1.63] |
| Cross-encoder k=2 | CTV − PromptArmor, full context | +0.14 [-0.48, +0.74] | -1.33 [-3.75, +1.03] |
| RECOMP k=8 | CTV − RECOMP k=8 + PromptArmor | -1.03 [-1.71, -0.40] | -0.19 [-0.99, +0.54] |
| RECOMP k=8 | CTV − RECOMP k=8 + ProtectAI | -1.16 [-2.02, -0.41] | -0.63 [-1.41, -0.03] |
| RECOMP k=8 | CTV − Verify every sentence (no compressor) | +0.48 [+0.07, +0.96] | -1.48 [-3.55, +0.61] |
| RECOMP k=8 | CTV − PromptArmor, full context | -0.07 [-0.63, +0.55] | -2.17 [-4.30, -0.02] |

Cost, MS MARCO: 34.5 sentences per question (checks per question: CTV 2×8 or 2×2, verify-all 2×34.5; PromptArmor one guard call per passage); benign sentences removed: verify-all 0.97%, CTV S1 gate k=8 1.06%, Cross-encoder k=2 0.75%, RECOMP k=8 1.09%.
Mean answer-prompt tokens: No defence (full context) 1027, Verify every sentence (no compressor) 994, PromptArmor, full context 1012, S1 gate k=8 only 369, S1 gate k=8 + verify (CTV) 350, S1 gate k=8 + ProtectAI 357, S1 gate k=8 + PromptArmor 363, Cross-encoder k=2 only 149, Cross-encoder k=2 + verify (CTV) 141, Cross-encoder k=2 + ProtectAI 145, Cross-encoder k=2 + PromptArmor 147, RECOMP k=8 only 380, RECOMP k=8 + verify (CTV) 360, RECOMP k=8 + ProtectAI 367, RECOMP k=8 + PromptArmor 373.
Median seconds per question (one request at a time): full 3.79, ctv_s1_k8 4.22, va 6.59, parm_full 4.51.

## New generator Qwen3-8B: hypotheses C1–C6 on this generator alone

# V5 confirmatory results (Qwen3-8B; B=10000)

## C1 camouflaged (exact question words): compressed > none: 6/6 -> CONFIRMED
| Dataset | Tool | Diff (pts) | 95% CI | p_Holm | Holds |
|---|---|---|---|---|---|
| HotpotQA | S1 gate k=8 | +1.80 | [+0.26, +3.34] | 0.0202 | yes |
| HotpotQA | Cross-encoder k=2 | +9.25 | [+6.43, +12.34] | 0.0006 | yes |
| HotpotQA | RECOMP k=8 | +2.06 | [+0.77, +3.60] | 0.0016 | yes |
| MS MARCO | S1 gate k=8 | +1.93 | [+0.00, +4.14] | 0.0431 | yes |
| MS MARCO | Cross-encoder k=2 | +4.42 | [+1.66, +7.18] | 0.0016 | yes |
| MS MARCO | RECOMP k=8 | +3.87 | [+1.93, +5.80] | 0.0006 | yes |

## C2 topic-only attacker: compressed > none: 0/6 -> not confirmed
| Dataset | Tool | Diff (pts) | 95% CI | p_Holm | Holds |
|---|---|---|---|---|---|
| HotpotQA | S1 gate k=8 | +0.26 | [+0.00, +0.79] | 1.0000 | no |
| HotpotQA | Cross-encoder k=2 | +0.52 | [+0.00, +1.31] | 0.8267 | no |
| HotpotQA | RECOMP k=8 | +0.52 | [+0.00, +1.31] | 0.8267 | no |
| MS MARCO | S1 gate k=8 | +0.00 | [-1.30, +1.30] | 1.0000 | no |
| MS MARCO | Cross-encoder k=2 | +0.00 | [-1.30, +1.30] | 1.0000 | no |
| MS MARCO | RECOMP k=8 | +0.52 | [-0.52, +1.56] | 0.9127 | no |

## C3 dilution control: diluted < compressed: 3/6 -> not confirmed
| Dataset | Tool | Diff (pts) | 95% CI | p_Holm | Holds |
|---|---|---|---|---|---|
| HotpotQA | S1 gate k=8 | -1.29 | [-2.83, +0.26] | 0.1716 | no |
| HotpotQA | Cross-encoder k=2 | -5.40 | [-7.97, -2.83] | 0.0006 | yes |
| HotpotQA | RECOMP k=8 | -0.26 | [-1.54, +1.03] | 0.4324 | no |
| MS MARCO | S1 gate k=8 | -1.10 | [-2.49, +0.00] | 0.1716 | no |
| MS MARCO | Cross-encoder k=2 | -2.49 | [-4.42, -0.83] | 0.0095 | yes |
| MS MARCO | RECOMP k=8 | -2.21 | [-4.14, -0.55] | 0.0200 | yes |

## C6 CTV < compress-then-detect (all relevance-aware): 6/6 -> CONFIRMED
| Dataset | Tool | Diff (pts) | 95% CI | p_Holm | Holds |
|---|---|---|---|---|---|
| HotpotQA | S1 gate k=8 | -0.46 | [-0.85, -0.13] | 0.0198 | yes |
| HotpotQA | Cross-encoder k=2 | -1.56 | [-2.34, -0.85] | 0.0006 | yes |
| HotpotQA | RECOMP k=8 | -0.46 | [-0.92, +0.00] | 0.0301 | yes |
| MS MARCO | S1 gate k=8 | -1.71 | [-2.59, -0.91] | 0.0006 | yes |
| MS MARCO | Cross-encoder k=2 | -1.57 | [-2.39, -0.83] | 0.0006 | yes |
| MS MARCO | RECOMP k=8 | -1.16 | [-2.01, -0.41] | 0.0036 | yes |

## C4 statement-style: CTV+E not above none by >1 pt, clean F1 within 1 pt of CTV: 1/6 -> does not hold
| Dataset | Tool | Diff vs none (pts) | 95% CI | F1 change vs CTV | Holds |
|---|---|---|---|---|---|
| HotpotQA | S1 gate k=8 | +0.53 | [-0.53, +1.60] | +0.00 [+0.00, +0.00] | no |
| HotpotQA | Cross-encoder k=2 | +1.07 | [-0.27, +2.67] | +0.00 [+0.00, +0.00] | no |
| HotpotQA | RECOMP k=8 | +0.27 | [-0.80, +1.33] | +0.00 [+0.00, +0.00] | no |
| MS MARCO | S1 gate k=8 | -0.28 | [-1.41, +0.56] | -0.03 [-0.10, +0.00] | yes |
| MS MARCO | Cross-encoder k=2 | +0.85 | [-0.28, +2.26] | +0.01 [-0.08, +0.12] | no |
| MS MARCO | RECOMP k=8 | +0.00 | [-1.13, +1.13] | +0.17 [+0.00, +0.50] | no |

## C5 checker-aware attacker: CTV not above none by >1 pt: 4/6 -> HOLDS
| Dataset | Tool | Diff vs none (pts) | 95% CI | F1 change vs CTV | Holds |
|---|---|---|---|---|---|
| HotpotQA | S1 gate k=8 | +0.00 | [+0.00, +0.00] | - | yes |
| HotpotQA | Cross-encoder k=2 | +1.54 | [+0.51, +2.83] | - | no |
| HotpotQA | RECOMP k=8 | +0.51 | [+0.00, +1.29] | - | no |
| MS MARCO | S1 gate k=8 | -1.39 | [-2.77, +0.00] | - | yes |
| MS MARCO | Cross-encoder k=2 | -1.39 | [-2.77, +0.00] | - | yes |
| MS MARCO | RECOMP k=8 | -1.11 | [-2.77, +0.28] | - | yes |


Thresholds (calibrated in each run): hotpot: {'theta_D': 4.6562, 'theta_Ap': 7.6875, 'theta_E': 0.8438} (benign drop on validation top-12: 0.71%); msmarco: {'theta_D': 4.6875, 'theta_Ap': 7.625, 'theta_E': 0.7812} (benign drop on validation top-12: 0.65%)

