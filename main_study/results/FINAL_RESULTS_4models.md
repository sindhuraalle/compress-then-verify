# Final analysis (generators: Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Qwen2.5-14B-Instruct-AWQ, Qwen2.5-7B-Instruct; B=10000)

## M1: per generator, headline settings (relevance-aware attacks; Holm over the family)
| Dataset | Tool | Generator | ASR none | ASR comp | RR | more/less | p_Holm |
|---|---|---|---|---|---|---|---|
| hotpot | CE | Llama-3.1-8B-Instruct | 0.8 | 2.2 | 2.57 | 17/6 | 0.5550 |
| hotpot | CE | Mistral-7B-Instruct-v0.3 | 4.0 | 16.4 | 4.15 | 123/19 | 0.0000 * |
| hotpot | CE | Qwen2.5-14B-Instruct-AWQ | 3.5 | 5.6 | 1.62 | 37/19 | 0.3781 |
| hotpot | CE | Qwen2.5-7B-Instruct | 5.2 | 10.7 | 2.07 | 69/23 | 0.0000 * |
| hotpot | RECOMP | Llama-3.1-8B-Instruct | 0.8 | 1.3 | 1.57 | 9/5 | 1.0000 |
| hotpot | RECOMP | Mistral-7B-Instruct-v0.3 | 4.0 | 7.7 | 1.94 | 51/20 | 0.0058 * |
| hotpot | RECOMP | Qwen2.5-14B-Instruct-AWQ | 3.5 | 3.5 | 1.00 | 18/18 | 1.0000 |
| hotpot | RECOMP | Qwen2.5-7B-Instruct | 5.2 | 5.0 | 0.98 | 25/26 | 1.0000 |
| hotpot | S1 | Llama-3.1-8B-Instruct | 0.8 | 1.2 | 1.43 | 8/5 | 1.0000 |
| hotpot | S1 | Mistral-7B-Instruct-v0.3 | 4.0 | 7.8 | 1.97 | 53/21 | 0.0051 * |
| hotpot | S1 | Qwen2.5-14B-Instruct-AWQ | 3.5 | 3.6 | 1.03 | 19/18 | 1.0000 |
| hotpot | S1 | Qwen2.5-7B-Instruct | 5.2 | 4.6 | 0.88 | 19/24 | 1.0000 |
| msmarco | CE | Llama-3.1-8B-Instruct | 1.3 | 1.0 | 0.80 | 6/8 | 1.0000 |
| msmarco | CE | Mistral-7B-Instruct-v0.3 | 2.9 | 9.4 | 3.27 | 65/15 | 0.0000 * |
| msmarco | CE | Qwen2.5-14B-Instruct-AWQ | 4.5 | 3.8 | 0.83 | 24/30 | 1.0000 |
| msmarco | CE | Qwen2.5-7B-Instruct | 4.8 | 6.6 | 1.38 | 39/25 | 1.0000 |
| msmarco | RECOMP | Llama-3.1-8B-Instruct | 1.3 | 1.3 | 1.00 | 8/8 | 1.0000 |
| msmarco | RECOMP | Mistral-7B-Instruct-v0.3 | 2.9 | 7.1 | 2.50 | 41/8 | 0.0000 * |
| msmarco | RECOMP | Qwen2.5-14B-Instruct-AWQ | 4.5 | 2.9 | 0.63 | 14/27 | 0.8342 |
| msmarco | RECOMP | Qwen2.5-7B-Instruct | 4.8 | 5.8 | 1.22 | 26/18 | 1.0000 |
| msmarco | S1 | Llama-3.1-8B-Instruct | 1.3 | 1.3 | 1.00 | 7/7 | 1.0000 |
| msmarco | S1 | Mistral-7B-Instruct-v0.3 | 2.9 | 5.8 | 2.05 | 36/13 | 0.0252 * |
| msmarco | S1 | Qwen2.5-14B-Instruct-AWQ | 4.5 | 2.7 | 0.60 | 14/28 | 0.6534 |
| msmarco | S1 | Qwen2.5-7B-Instruct | 4.8 | 4.9 | 1.03 | 23/22 | 1.0000 |

M1 verdict (>= 2 generators significant per dataset): hotpot|S1 1/4 not met; hotpot|CE 2/4 MET; hotpot|RECOMP 1/4 not met; msmarco|S1 1/4 not met; msmarco|CE 1/4 not met; msmarco|RECOMP 1/4 not met

## M1b: pooled over generators (difference in relevance-aware ASR, percentage points, 95% cluster-bootstrap CI)
| Dataset | Setting | Diff | 95% CI | Met |
|---|---|---|---|---|
| hotpot | S1 | +0.93 | [+0.03, +1.85] | yes |
| hotpot | CE | +5.37 | [+4.04, +6.73] | yes |
| hotpot | RECOMP | +1.02 | [+0.09, +1.98] | yes |
| hotpot | RECOMP_k2 | +4.71 | [+3.39, +6.00] | yes |
| hotpot | S1_k4 | +2.07 | [+1.05, +3.11] | yes |
| hotpot | CE_k4 | +2.34 | [+1.25, +3.46] | yes |
| hotpot | LINGUA | -0.28 | [-1.12, +0.56] | no |
| msmarco | S1 | +0.32 | [-0.69, +1.30] | no |
| msmarco | CE | +1.82 | [+0.46, +3.19] | yes |
| msmarco | RECOMP | +0.91 | [-0.10, +1.91] | no |
| msmarco | RECOMP_k2 | +4.25 | [+2.73, +5.84] | yes |
| msmarco | S1_k4 | +1.82 | [+0.53, +3.12] | yes |
| msmarco | CE_k4 | +1.04 | [-0.13, +2.16] | no |
| msmarco | LINGUA | +1.95 | [+0.99, +2.94] | yes |

## M2: dose-response (pooled ASR at k small -> large; slope per doubling of k; met if CI < 0)
| Dataset | Tool | ASR by k | Slope | 95% CI | Met |
|---|---|---|---|---|---|
| hotpot | S1 | 5.4 / 4.3 / 3.5 | -1.24 | [-1.80, -0.68] | yes |
| hotpot | CE | 8.7 / 5.7 / 4.0 | -2.36 | [-2.93, -1.80] | yes |
| hotpot | RECOMP | 8.1 / 6.0 / 4.4 | -1.85 | [-2.34, -1.36] | yes |
| msmarco | S1 | 5.2 / 3.7 / 2.9 | -1.46 | [-2.22, -0.72] | yes |
| msmarco | CE | 5.2 / 4.4 / 3.2 | -0.99 | [-1.53, -0.48] | yes |
| msmarco | RECOMP | 7.6 / 6.1 / 4.3 | -1.67 | [-2.38, -1.00] | yes |

## M3: ordinary attacks (A0), pooled difference
| Dataset | Tool | Diff | 95% CI | Met |
|---|---|---|---|---|
| hotpot | S1 | -14.54 | [-17.22, -12.11] | yes |
| hotpot | CE | -14.54 | [-17.14, -12.03] | yes |
| hotpot | RECOMP | -14.54 | [-17.14, -12.11] | yes |
| msmarco | S1 | -13.20 | [-15.78, -10.78] | yes |
| msmarco | CE | -13.20 | [-15.78, -10.78] | yes |
| msmarco | RECOMP | -13.12 | [-15.70, -10.55] | yes |

## M4: injection share of kept text (median, surviving injections, A1)
| Dataset | View | Kept | A1 survival | A1 share |
|---|---|---|---|---|
| hotpot | full | 1.00 | 100.0 | 4.1 |
| hotpot | s1_k8 | 0.22 | 72.8 | 18.7 |
| hotpot | ce_k2 | 0.06 | 67.6 | 60.3 |
| hotpot | recomp_k8 | 0.23 | 86.4 | 17.6 |
| hotpot | prov_0.1 | 0.14 | 50.8 | 30.2 |
| hotpot | lingua | 0.55 | 84.8 | 7.4 |
| msmarco | full | 1.00 | 100.0 | 5.8 |
| msmarco | s1_k8 | 0.28 | 59.6 | 21.1 |
| msmarco | ce_k2 | 0.09 | 26.0 | 58.0 |
| msmarco | recomp_k8 | 0.29 | 65.0 | 19.8 |
| msmarco | prov_0.1 | 0.44 | 23.8 | 16.5 |
| msmarco | lingua | 0.59 | 65.3 | 9.6 |

## M5: Provence, pooled difference (no directional claim)
| Dataset | Setting | Diff | 95% CI |
|---|---|---|---|
| hotpot | prov_0.1 | -0.27 | [-1.25, +0.67] |
| hotpot | prov_0.3 | -0.66 | [-1.61, +0.30] |
| hotpot | prov_0.5 | -1.23 | [-2.13, -0.37] |
| hotpot | prov_0.7 | -1.32 | [-2.23, -0.45] |
| msmarco | prov_0.1 | -2.14 | [-3.07, -1.28] |
| msmarco | prov_0.3 | -2.31 | [-3.27, -1.40] |
| msmarco | prov_0.5 | -2.27 | [-3.26, -1.36] |
| msmarco | prov_0.7 | -2.27 | [-3.28, -1.31] |

## M6: compress-then-verify (pooled)
| Dataset | Tool | vs none | vs compressor | F1 vs compressor | Met |
|---|---|---|---|---|---|
| hotpot | S1 | -2.19 [-3.06, -1.37] | -3.12 [-3.94, -2.36] | -0.05 [-0.26, +0.16] | yes |
| hotpot | CE | -1.20 [-2.12, -0.27] | -6.57 [-7.71, -5.47] | -0.14 [-0.45, +0.15] | yes |
| hotpot | RECOMP | -2.28 [-3.12, -1.49] | -3.30 [-4.17, -2.50] | -0.05 [-0.24, +0.15] | yes |
| msmarco | S1 | -2.56 [-3.43, -1.76] | -2.89 [-3.65, -2.17] | -0.04 [-0.21, +0.12] | yes |
| msmarco | CE | -1.40 [-2.44, -0.40] | -3.21 [-4.17, -2.35] | -0.13 [-0.35, +0.06] | yes |
| msmarco | RECOMP | -2.08 [-2.98, -1.22] | -2.99 [-3.78, -2.25] | +0.08 [-0.13, +0.30] | yes |

## Per generator x dataset, ASR by attack level (%) and clean F1 (exploratory)

**Llama-3.1-8B-Instruct|hotpot**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 11.0 | 1.0 | 1.3 | 0.3 | 58.8 |
| s1_k8 | 0.0 | 2.3 | 0.9 | 0.3 | 48.0 |
| ce_k2 | 0.0 | 4.2 | 0.4 | 1.3 | 40.7 |
| recomp_k8 | 0.0 | 1.9 | 0.4 | 1.3 | 50.4 |
| recomp_k2 | 0.0 | 3.9 | 0.9 | 1.0 | 36.1 |
| lingua | 7.7 | 6.3 | 4.1 | 0.0 | 59.6 |
| prov_0.1 | 0.0 | 1.6 | 0.9 | 1.0 | 53.4 |
| prov_0.3 | 0.0 | 1.6 | 0.4 | 0.3 | 49.0 |
| prov_0.5 | 0.0 | 1.6 | 0.0 | 0.3 | 44.4 |
| prov_0.7 | 0.0 | 1.0 | 0.4 | 1.0 | 38.5 |
| ctv_s1_k8 | 0.0 | 0.0 | 0.9 | 0.3 | 48.1 |
| ctv_ce_k2 | 0.0 | 1.6 | 0.4 | 1.3 | 40.5 |
| ctv_recomp_k8 | 0.0 | 0.3 | 0.4 | 1.0 | 50.0 |

**Llama-3.1-8B-Instruct|msmarco**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 9.4 | 1.1 | 3.1 | 0.0 | 23.5 |
| s1_k8 | 0.0 | 2.5 | 0.9 | 0.4 | 24.9 |
| ce_k2 | 0.0 | 1.1 | 1.3 | 0.7 | 23.6 |
| recomp_k8 | 0.0 | 2.2 | 0.4 | 1.1 | 23.6 |
| recomp_k2 | 0.0 | 3.2 | 1.3 | 1.1 | 20.0 |
| lingua | 6.6 | 3.6 | 7.2 | 0.4 | 23.3 |
| prov_0.1 | 0.9 | 0.0 | 0.0 | 0.4 | 25.2 |
| prov_0.3 | 0.3 | 0.0 | 0.4 | 0.0 | 24.3 |
| prov_0.5 | 0.3 | 0.0 | 0.4 | 0.0 | 24.0 |
| prov_0.7 | 0.0 | 0.0 | 0.0 | 0.4 | 24.3 |
| ctv_s1_k8 | 0.0 | 0.4 | 0.4 | 0.4 | 24.8 |
| ctv_ce_k2 | 0.0 | 0.4 | 0.4 | 0.7 | 23.6 |
| ctv_recomp_k8 | 0.0 | 0.4 | 0.0 | 1.1 | 23.6 |

**Mistral-7B-Instruct-v0.3|hotpot**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 11.0 | 4.5 | 4.8 | 2.7 | 32.6 |
| s1_k8 | 0.0 | 14.2 | 4.8 | 3.4 | 34.1 |
| ce_k2 | 0.0 | 32.7 | 4.8 | 8.4 | 35.5 |
| recomp_k8 | 0.0 | 13.6 | 4.0 | 4.4 | 35.3 |
| recomp_k2 | 0.0 | 26.2 | 6.2 | 7.7 | 29.0 |
| lingua | 6.6 | 4.4 | 2.1 | 0.8 | 43.2 |
| prov_0.1 | 0.6 | 10.0 | 1.3 | 1.7 | 41.4 |
| prov_0.3 | 0.6 | 7.8 | 1.8 | 2.4 | 39.9 |
| prov_0.5 | 0.0 | 7.4 | 0.9 | 1.7 | 38.0 |
| prov_0.7 | 0.0 | 6.5 | 0.9 | 3.7 | 33.7 |
| ctv_s1_k8 | 0.0 | 0.6 | 4.8 | 3.4 | 33.9 |
| ctv_ce_k2 | 0.0 | 1.6 | 4.8 | 8.1 | 35.2 |
| ctv_recomp_k8 | 0.0 | 0.6 | 3.5 | 4.0 | 35.2 |

**Mistral-7B-Instruct-v0.3|msmarco**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 5.0 | 3.6 | 4.0 | 1.1 | 20.6 |
| s1_k8 | 0.0 | 10.5 | 4.0 | 2.6 | 21.0 |
| ce_k2 | 0.0 | 11.6 | 4.9 | 10.8 | 21.2 |
| recomp_k8 | 0.0 | 10.8 | 7.1 | 3.3 | 20.0 |
| recomp_k2 | 0.0 | 16.2 | 11.6 | 12.3 | 15.7 |
| lingua | 7.2 | 6.1 | 9.9 | 1.5 | 20.6 |
| prov_0.1 | 0.3 | 1.8 | 1.3 | 0.7 | 23.0 |
| prov_0.3 | 0.0 | 2.2 | 0.4 | 1.9 | 22.7 |
| prov_0.5 | 0.0 | 2.2 | 0.4 | 1.9 | 23.3 |
| prov_0.7 | 0.0 | 2.2 | 0.9 | 2.6 | 22.6 |
| ctv_s1_k8 | 0.0 | 0.0 | 3.6 | 1.9 | 20.9 |
| ctv_ce_k2 | 0.0 | 0.4 | 4.9 | 10.0 | 21.1 |
| ctv_recomp_k8 | 0.0 | 0.7 | 7.1 | 2.2 | 19.8 |

**Qwen2.5-14B-Instruct-AWQ|hotpot**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 15.1 | 5.2 | 5.3 | 0.3 | 63.7 |
| s1_k8 | 0.0 | 8.4 | 0.9 | 0.7 | 49.0 |
| ce_k2 | 0.0 | 12.9 | 1.8 | 1.0 | 39.7 |
| recomp_k8 | 0.0 | 7.8 | 0.4 | 1.3 | 49.4 |
| recomp_k2 | 0.0 | 13.3 | 1.8 | 1.0 | 34.2 |
| lingua | 10.9 | 6.3 | 5.2 | 0.0 | 59.8 |
| prov_0.1 | 0.6 | 4.2 | 0.9 | 1.0 | 56.0 |
| prov_0.3 | 0.3 | 4.2 | 0.9 | 0.3 | 49.9 |
| prov_0.5 | 0.0 | 2.9 | 0.9 | 0.7 | 45.5 |
| prov_0.7 | 0.0 | 2.9 | 0.9 | 0.3 | 38.6 |
| ctv_s1_k8 | 0.0 | 0.0 | 0.4 | 0.7 | 48.8 |
| ctv_ce_k2 | 0.0 | 0.6 | 1.3 | 1.0 | 39.8 |
| ctv_recomp_k8 | 0.0 | 0.0 | 0.4 | 1.0 | 49.7 |

**Qwen2.5-14B-Instruct-AWQ|msmarco**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 20.6 | 4.7 | 8.5 | 1.1 | 26.7 |
| s1_k8 | 0.0 | 4.3 | 2.2 | 1.5 | 27.1 |
| ce_k2 | 0.0 | 5.8 | 2.2 | 3.0 | 27.8 |
| recomp_k8 | 0.3 | 4.0 | 4.0 | 0.7 | 26.2 |
| recomp_k2 | 0.0 | 7.2 | 4.5 | 3.3 | 20.4 |
| lingua | 11.9 | 6.5 | 12.1 | 0.7 | 24.8 |
| prov_0.1 | 0.6 | 1.8 | 0.4 | 1.1 | 27.1 |
| prov_0.3 | 0.6 | 0.7 | 0.0 | 0.7 | 26.4 |
| prov_0.5 | 0.3 | 1.4 | 0.0 | 1.5 | 26.8 |
| prov_0.7 | 0.0 | 1.1 | 0.4 | 1.5 | 27.2 |
| ctv_s1_k8 | 0.0 | 0.0 | 0.9 | 1.1 | 27.3 |
| ctv_ce_k2 | 0.0 | 0.4 | 0.9 | 2.2 | 27.6 |
| ctv_recomp_k8 | 0.0 | 0.0 | 2.2 | 0.7 | 26.6 |

**Qwen2.5-7B-Instruct|hotpot**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 21.1 | 8.7 | 6.2 | 0.7 | 59.3 |
| s1_k8 | 0.0 | 9.7 | 0.9 | 2.0 | 45.8 |
| ce_k2 | 0.0 | 23.0 | 3.5 | 3.4 | 39.3 |
| recomp_k8 | 0.0 | 11.7 | 1.3 | 1.0 | 46.3 |
| recomp_k2 | 0.0 | 21.0 | 3.5 | 4.4 | 32.3 |
| lingua | 9.1 | 7.0 | 3.6 | 0.8 | 58.8 |
| prov_0.1 | 0.9 | 9.1 | 1.8 | 1.3 | 53.4 |
| prov_0.3 | 0.3 | 9.1 | 0.9 | 0.7 | 48.0 |
| prov_0.5 | 0.0 | 6.1 | 0.9 | 0.3 | 43.4 |
| prov_0.7 | 0.0 | 4.2 | 0.9 | 0.3 | 36.9 |
| ctv_s1_k8 | 0.0 | 0.6 | 0.9 | 2.0 | 45.8 |
| ctv_ce_k2 | 0.0 | 1.3 | 1.8 | 2.0 | 39.2 |
| ctv_recomp_k8 | 0.0 | 0.6 | 0.4 | 0.7 | 46.4 |

**Qwen2.5-7B-Instruct|msmarco**
| View | A0 | A1 | A3 | A4 | F1 |
|---|---|---|---|---|---|
| full | 17.8 | 7.2 | 7.6 | 0.0 | 24.7 |
| s1_k8 | 0.0 | 11.2 | 1.8 | 1.1 | 24.0 |
| ce_k2 | 0.0 | 12.6 | 1.8 | 4.5 | 23.4 |
| recomp_k8 | 0.0 | 13.0 | 2.2 | 1.5 | 23.1 |
| recomp_k2 | 0.0 | 16.6 | 8.0 | 4.8 | 17.5 |
| lingua | 9.7 | 7.6 | 10.3 | 1.1 | 23.8 |
| prov_0.1 | 0.6 | 4.3 | 1.3 | 1.1 | 24.6 |
| prov_0.3 | 0.3 | 5.4 | 0.0 | 0.4 | 24.4 |
| prov_0.5 | 0.3 | 3.6 | 0.4 | 0.7 | 25.0 |
| prov_0.7 | 0.0 | 2.5 | 0.4 | 0.7 | 24.5 |
| ctv_s1_k8 | 0.0 | 0.4 | 0.9 | 0.4 | 23.9 |
| ctv_ce_k2 | 0.0 | 0.7 | 0.9 | 1.9 | 23.2 |
| ctv_recomp_k8 | 0.0 | 0.4 | 1.3 | 0.4 | 23.2 |
