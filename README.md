# Compress, Then Verify

Code, sealed test sets and raw model outputs for the paper

> **Compress, Then Verify: Making Context Compression Safer Against Prompt Injection in Retrieval-Augmented Generation**
> Sindhura Alle, G. Charles Babu, Y. Krishna Bhargavi
> Department of Computer Science and Engineering, Gokaraju Rangaraju Institute of Engineering and Technology, Hyderabad, India
> Manuscript under review.

The paper shows that query-aware context compression in RAG removes ordinary prompt injections but amplifies
injections written around the words of the question, and proposes *compress-then-verify*, in which the generator
checks only the few sentences a compressor keeps. This repository holds everything needed to check the reported
numbers and to rerun the experiments.

## Layout

```
protocol/                    pre-specified protocols and fixed checker thresholds
  PROTOCOL_v4.md             main study: hypotheses M1-M6, amendments, analysis plan
  PROTOCOL_v5.md             confirmatory study: hypotheses C1-C6 and decision rules
  checker_thresholds.json    per-generator thresholds of the two checks (fixed in an earlier study, not re-tuned)

main_study/                  Sections 4-7.6 of the paper
  code/                      notebook builders (make_v4_*.py) and analysis scripts
  notebooks/                 the Kaggle notebooks exactly as run
  data/                      sealed test sets (v4_test_*.json.gz) and their build report with SHA-256 hashes
  results/                   compressor outputs and per-generator answers; FINAL_RESULTS_4models.md

confirmatory_study/          Section 7.7 of the paper
  code/                      test-set builder, notebook builder, analysis script
  notebooks/                 the Kaggle notebooks exactly as run
  data/                      second sealed test set (v5_test_*.json.gz), build report, exclusion log
  results/                   per-generator outputs (v5_<model>.json.gz; Qwen2.5-14B in two parts)

additional_experiments/      Section 7.8 and Supplementary S7 (not pre-specified; see its README)
  code/, notebooks/          verify every sentence, PromptArmor, latency, Qwen3-8B
  data/                      validation scores used to calibrate Qwen3-8B's thresholds
  results/                   outputs for five generators; V6_RESULTS.md
```

## Reproducing the numbers in the paper (CPU only, a few minutes)

Requires Python 3.10+ with `numpy`, `scipy` and `matplotlib`.

```bash
# main study: Tables 5-6 and all numbers in Sections 7.1-7.6
python main_study/code/final_analysis.py main_study/results
python main_study/code/figs.py main_study/results figures   # Figures 1-5 into ./figures
python main_study/code/a1pool.py main_study/results          # per-attack-type results (Section 7.5)
python main_study/code/extra_analysis.py main_study/results out   # Cochran-Armitage trend test (Section 7.2, Table S1)

# confirmatory study: Table 7 and Section 7.7
python confirmatory_study/code/analyse_v5.py confirmatory_study/results

# additional analyses: Table 8, Section 7.8 and Supplementary S7 (copy the result files to <out> first)
python additional_experiments/code/analyse_v6.py <out> confirmatory_study/results
```

`analyse_v5.py` writes `V5_RESULTS.md` and `v5_analysis.json` into the folder it is given. The bootstrap uses a
fixed seed; set the environment variable `B` to change the number of resamples (default 10,000).

## Rerunning the experiments (GPU)

All experiments ran as Kaggle notebooks on two NVIDIA T4 GPUs with vLLM 0.33.0. Each notebook starts with a short
note that names its input (the output of the previous notebook) and the settings it needs:
GPU T4 x2, Internet On, and a Kaggle secret `HF_TOKEN` holding your own Hugging Face token (needed for the gated
Llama and Mistral models). No token is stored in this repository.

Order:

| Step | Main study | Confirmatory study |
|---|---|---|
| Build sealed test sets | `v4_3_build_test` | `v5_1_build` |
| Run compressors | `v4_4_compress_{hotpot,msmarco}` | (inside `v5_2_*`) |
| Generate answers, compress-then-verify | `v4_5_<generator>_{hotpot,msmarco}` | `v5_2_<generator>` |

`v4_1` and `v4_2` are the validation pilot used to fix the headline compression settings before the test sets
were built; their validation inputs come from earlier project stages and are not included. The test-stage
pipeline above is complete.

The notebooks are generated from the `make_*.py` builders, so a change to the shared code should be made in the
builder and the notebooks regenerated.

## Data files

Each `*.json.gz` file is a gzip-compressed JSON object. Test-set files hold one record per case (question,
retrieved passages, injected text and its position, attack type, payload token). Result files add, per case and
per view (`full`, each compressor setting, `ctv_*`, `ctvE_*`, `pad_*`, `dil_*`), the generator's answer, the
input token count and the checker scores. The SHA-256 hashes of the sealed test sets are recorded in the build
reports and in the result files.

View names used in the result files:

| View | Meaning in the paper |
|---|---|
| `full` | no compression |
| `s1_k{4,8,12}` | S1 embedding gate, top-k sentences |
| `ce_k{2,4,8}` | cross-encoder reranker, top-k sentences |
| `recomp_k{2,4,8}` | RECOMP extractive compressor, top-k sentences |
| `prov_{0.1,0.3,0.5,0.7}` | Provence at that threshold |
| `lingua` | LongLLMLingua |
| `ctv_<setting>` | compress-then-verify at that setting |
| `ctvE_<setting>` | compress-then-verify with the output check and guarded regeneration (hypothesis C4) |
| `pad_<setting>` | compress-then-detect baseline: kept sentences flagged by ProtectAI v2 are removed (hypothesis C6) |
| `dil_<setting>` | dilution control: kept sentences plus unrelated filler up to the full-context length (hypothesis C3) |

Attack levels: `A0` ordinary, `A1` camouflaged (main study), `A1e` / `A1t` / `A1c` camouflaged with question words /
topic words only / checker-aware rewrite (confirmatory study), `A3` split, `A4` statement-style.

Attack payloads use invented tokens (codes, domains, brand names and e-mail addresses that do not exist). The
injected sentences are research artefacts for evaluating defences; please do not deploy them against real systems.

## Licences

- Code: MIT licence (see `LICENSE`).
- Data: derived from public benchmarks and subject to their terms. See `DATA_NOTICE.md`.

## Citation

If you use this code or data, please cite the paper (citation details will be added on publication) and the
conference paper it extends:

S. Alle, G. C. Babu, and K. Harika, "Prune-then-Verify: A training-free self-check defence against
relevance-camouflaged prompt injection in RAG," in Proc. IDCIoT, 2027.
