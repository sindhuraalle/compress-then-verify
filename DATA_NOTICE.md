# Data notice

The test sets and result files in this repository are derived from two public benchmarks. The licence in
`LICENSE` covers the code only; the data remain subject to the terms of their sources.

**HotpotQA** (Yang et al., EMNLP 2018). Questions and Wikipedia passages from the development set, distractor
setting. HotpotQA is distributed under the Creative Commons Attribution-ShareAlike 4.0 licence (CC BY-SA 4.0);
the HotpotQA-derived files here are shared under the same licence.

**MS MARCO v2.1** (Bajaj et al., 2016). Queries and web passages from the development set. Microsoft provides
MS MARCO for non-commercial research purposes only, without warranty. The MS MARCO-derived files here are shared
on the same terms: for non-commercial research use only. Anyone who owns a document included here and wants it
removed can open an issue in this repository.

**Added content.** The injected sentences, payload tokens, compressor outputs, model answers and checker scores
were produced by the authors with open models (OLMo-2-7B-Instruct as attacker; Qwen2.5-7B/14B, Llama-3.1-8B,
Mistral-7B-v0.3 and Qwen3-8B as generators). Model outputs may also be subject to the licences of those models. All payload
tokens are invented. The attack text is provided to evaluate defences and must not be used against deployed
systems.

Please cite the original datasets as well as the paper when using these files.
