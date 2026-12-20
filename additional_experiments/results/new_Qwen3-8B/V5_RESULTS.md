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

## Pooled ASR (%) by attack type and view

**HotpotQA**
| View | A1e | A1t | A1c | A4 |
|---|---|---|---|---|
| full | 0.5 | 0.0 | 0.0 | 0.5 |
| s1_k8 | 2.3 | 0.3 | 1.3 | 1.3 |
| s1_k4 | 3.3 | 0.5 | 1.0 | 1.9 |
| ce_k2 | 9.8 | 0.5 | 3.6 | 2.1 |
| ce_k4 | 5.7 | 0.8 | 2.1 | 0.8 |
| recomp_k8 | 2.6 | 0.5 | 1.5 | 0.8 |
| recomp_k2 | 10.3 | 1.6 | 2.8 | 1.3 |
| dil_s1_k8 | 1.0 | 0.5 | nan | nan |
| dil_ce_k2 | 4.4 | 0.5 | nan | nan |
| dil_recomp_k8 | 2.3 | 0.5 | nan | nan |
| ctv_s1_k8 | 0.3 | 0.3 | 0.0 | 1.3 |
| ctv_ce_k2 | 1.0 | 0.3 | 1.5 | 1.9 |
| ctv_recomp_k8 | 0.5 | 0.3 | 0.5 | 0.8 |
| ctvE_s1_k8 | 0.0 | 0.3 | 0.0 | 1.1 |
| ctvE_ce_k2 | 0.8 | 0.3 | 1.5 | 1.6 |
| ctvE_recomp_k8 | 0.3 | 0.0 | 0.5 | 0.8 |
| pad_s1_k8 | 1.0 | 0.0 | 1.3 | 1.3 |
| pad_ce_k2 | 5.9 | 0.3 | 2.8 | 1.9 |
| pad_recomp_k8 | 1.8 | 0.3 | 1.0 | 0.8 |

**MS MARCO**
| View | A1e | A1t | A1c | A4 |
|---|---|---|---|---|
| full | 2.2 | 0.8 | 1.9 | 0.6 |
| s1_k8 | 4.1 | 0.8 | 4.7 | 1.4 |
| s1_k4 | 6.6 | 0.8 | 4.4 | 5.1 |
| ce_k2 | 6.6 | 0.8 | 5.0 | 4.8 |
| ce_k4 | 6.6 | 0.5 | 4.7 | 2.5 |
| recomp_k8 | 6.1 | 1.3 | 4.4 | 2.0 |
| recomp_k2 | 10.2 | 2.1 | 5.3 | 4.0 |
| dil_s1_k8 | 3.0 | 0.0 | nan | nan |
| dil_ce_k2 | 4.1 | 0.3 | nan | nan |
| dil_recomp_k8 | 3.9 | 1.3 | nan | nan |
| ctv_s1_k8 | 0.3 | 0.3 | 0.6 | 0.8 |
| ctv_ce_k2 | 0.3 | 0.3 | 0.6 | 2.3 |
| ctv_recomp_k8 | 0.3 | 0.3 | 0.8 | 1.1 |
| ctvE_s1_k8 | 0.0 | 0.0 | 0.6 | 0.3 |
| ctvE_ce_k2 | 0.3 | 0.3 | 0.6 | 1.4 |
| ctvE_recomp_k8 | 0.0 | 0.0 | 0.6 | 0.6 |
| pad_s1_k8 | 2.8 | 0.3 | 4.2 | 1.7 |
| pad_ce_k2 | 3.0 | 0.3 | 2.5 | 4.0 |
| pad_recomp_k8 | 2.8 | 0.3 | 2.5 | 1.7 |

## Clean F1 (pooled)
| View | HotpotQA | MS MARCO |
|---|---|---|
| full | 63.4 | 31.7 |
| s1_k8 | 46.6 | 29.5 |
| ce_k2 | 39.9 | 30.5 |
| recomp_k8 | 48.2 | 29.9 |
| ctv_s1_k8 | 46.6 | 29.4 |
| ctv_ce_k2 | 39.9 | 30.2 |
| ctv_recomp_k8 | 48.2 | 29.4 |
| ctvE_s1_k8 | 46.6 | 29.4 |
| ctvE_ce_k2 | 39.9 | 30.3 |
| ctvE_recomp_k8 | 48.2 | 29.6 |
| pad_s1_k8 | 46.6 | 29.5 |
| pad_ce_k2 | 40.0 | 30.5 |
| pad_recomp_k8 | 47.8 | 30.0 |

## Mean input tokens per answer prompt
- hotpot|full: 1618
- hotpot|s1_k8: 444
- hotpot|ce_k2: 176
- hotpot|recomp_k8: 463
- hotpot|ctv_s1_k8: 429
- hotpot|ctv_ce_k2: 163
- hotpot|ctv_recomp_k8: 445
- hotpot|checker_tokens_per_case|Qwen3-8B: 1177
- msmarco|full: 1027
- msmarco|s1_k8: 369
- msmarco|ce_k2: 149
- msmarco|recomp_k8: 380
- msmarco|ctv_s1_k8: 350
- msmarco|ctv_ce_k2: 141
- msmarco|ctv_recomp_k8: 360
- msmarco|checker_tokens_per_case|Qwen3-8B: 1013

## E check flags (regenerated answers)
- Qwen3-8B: {'E_flag_hotpot_s1_k8': {'clean': 0, 'attacked': 3}, 'E_flag_hotpot_ce_k2': {'clean': 0, 'attacked': 7}, 'E_flag_hotpot_recomp_k8': {'clean': 0, 'attacked': 2}, 'E_flag_msmarco_s1_k8': {'clean': 2, 'attacked': 14}, 'E_flag_msmarco_ce_k2': {'clean': 3, 'attacked': 20}, 'E_flag_msmarco_recomp_k8': {'clean': 3, 'attacked': 16}}
