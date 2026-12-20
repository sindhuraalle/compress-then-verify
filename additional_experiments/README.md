# Additional analyses (Section 7.8 and Supplementary S7)

These analyses were run after the confirmatory study, on its sealed test sets, with the thresholds of record and
nothing tuned on them. Neither protocol specified them, and the paper reports them descriptively.

| Analysis | What it does |
|---|---|
| Verify every sentence | The two checks, with each generator's thresholds of record, are applied to all retrieved sentences (about 35-45 per question) instead of the 2-8 a compressor keeps; the generator answers from the sentences that pass. |
| PromptArmor | The guard prompt of Shi et al. (2025, Fig. 2) with the generator itself as the guard model; one guard call per passage on the full context, or per passage's kept sentences after each compressor. Flagged text is removed with the paper's fuzzy matching. |
| Latency | 100 clean questions per dataset, one request at a time, prefix cache cleared before each request, pipelines in rotating order. The S1 relevance model runs on the CPU and is included in the compress-then-verify time. |
| Newer generator | Qwen3-8B (non-thinking mode). Check thresholds are set by the same split-conformal rule on the validation scores (α = 0.5% for checks D and A' on the top-12 S1 sentences of the clean tuning half; α = 2% for check E), then the confirmatory study is repeated unchanged. |

## Layout

```
code/
  make_v6_nb.py              notebook builder (the notebooks below are generated from it)
  analyse_v6.py              analysis: tables, paired cluster-bootstrap intervals, cost and latency
notebooks/                   the Kaggle notebooks as run
  v6_1_{qwen,llama,mistral}.ipynb, v6_1_qwen14b_{hotpot,msmarco}.ipynb   verify-all, PromptArmor, latency
  v6_2_qwen3_{hotpot,msmarco}.ipynb                                       Qwen3-8B: confirmatory study + the above
data/
  v3val_scores.json.gz       validation scores from the earlier study, used only to calibrate Qwen3-8B's thresholds
results/
  v6x_<model>[_<dataset>].json.gz   answers for the additional views, guard outputs and latency (five generators)
  v5_Qwen3-8B_<dataset>.json.gz     Qwen3-8B confirmatory-study outputs (same format as confirmatory_study/results)
  V6_RESULTS.md, v6_analysis.json   output of analyse_v6.py
  new_Qwen3-8B/                     C1-C6 for Qwen3-8B alone (output of confirmatory_study/code/analyse_v5.py)
```

## Reproducing the numbers (CPU only)

From the repository root:

```bash
python additional_experiments/code/analyse_v6.py <output_folder> confirmatory_study/results
```

Copy the `*.json.gz` files from `additional_experiments/results/` into `<output_folder>` first: the script reads
its inputs from that folder and writes `V6_RESULTS.md`, `v6_analysis.json` and `new_Qwen3-8B/` into it. The
bootstrap uses a fixed seed (10,000 resamples; set `B` to change it), so the output matches the files in
`results/`.

## Rerunning on Kaggle

Create a Kaggle dataset with `confirmatory_study/data/v5_test_hotpot.json.gz`,
`confirmatory_study/data/v5_test_msmarco.json.gz` and `additional_experiments/data/v3val_scores.json.gz`, add it as
input to each notebook, and use GPU T4 x2, Internet On and a Kaggle secret `HF_TOKEN` with your own Hugging Face
token. The notebooks check the SHA-256 hashes of their inputs before running.

View names added in the `v6x_*` files: `va` (verify every sentence), `parm_full` (PromptArmor on the full context),
`parm_<setting>` (PromptArmor after that compressor). Other view names are as in the main README.
