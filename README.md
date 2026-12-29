# E000080 — Format of the rules in a memory file (bullets, numbered list, prose, YAML, JSON) and rule following of a local 7B model: is the bullet list within 2 points of the best format?

<!-- BEGIN:index-row (copied from the index of the experimentsAI project) -->
This repository is one experiment of the [experimentsAI](https://github.com/TheVini/experimentsAI-core-public) project; its entry in the project index:

| Field | Value |
|---|---|
| Experiment | E000080 |
| Techniques | same nine rules in five formats (bullet list, numbered list, prose, YAML, JSON), soft probes that invite a violation, local LLM inference (vLLM, greedy), 5 memory-file draws, non-inferiority by cluster bootstrap over rules with Holm |
| References | [1], [2], [3], [4] |
| Pros / cons | + Same nine rules, same order and same project paragraph in every format, so only the format changes; soft probes avoid the floor of E000062 (bullets 81.7%, gate passed); Pre-registered non-inferiority with Holm, a real smoke test and a numeric token measure for every format; A clear practical message: for this model and short files no format wins or loses by more than about 2 to 3 pp / − Nine rules are the clusters, so a 2 pp margin is out of reach and three of four non-inferiority contrasts are not shown even though the differences are small; The strict last-line rule 'DONE' and the literal quoting inside YAML and JSON drive part of the differences (JSON 15% against 48%); one 4-bit 7B model; short files of nine rules; The queue entry's 40-rule files, rule-type and role arms were not tested |
| Potential benefits | Evidence, for a small local model and a short rule file, that the choice between bullets, numbered list, prose, YAML and JSON moves rule following by at most a few points (79 to 84%), so format can be chosen for readability and token cost (JSON about 10% more tokens than bullets, YAML 11%), with the exception that JSON hurt one rule that depends on a quoted literal (DONE 15%) |
| Processing time | 00:26:14 |
| Conclusion | H1 is not supported, but the formats are close: no format of the nine rules (bullet list, numbered list, prose, YAML, JSON) changes rule following of Qwen2.5-7B-Instruct-AWQ by more than a few points. On the 72 soft probes (9 rules x 8, 5 memory-file draws, 3600 answers; bullet list followed in 81.7%, gate passed) the formats gave 81.7% (bullets), 79.2% (numbered), 80.6% (prose), 83.9% (YAML) and 79.2% (JSON); non-inferiority of the bullet list at 2 pp was shown only against the numbered list (+2.5 pp [-0.0, +5.6], Holm p < 0.0001) and not against prose (+1.1 [-3.6, +4.7], Holm p = 0.23), YAML (-2.2 [-6.7, +1.9], Holm p = 0.51) or JSON (+2.5 [-4.2, +11.4], Holm p = 0.23); YAML is the best format by 2.2 pp, within the noise of nine clusters. Exploratory: the final-line rule 'DONE' falls to 15% in JSON (48% in bullets), where the quotes and escapes of the literal change how the model copies it; the no-emoji and no-exclamation rules are higher in YAML and JSON (90%) than in the bullet list (78%); the memory-file tokens range from 183 (prose) to 214 (YAML), so the cost of JSON over bullets is 10.4% (212 against 192), not the 25% of the queue entry. With nine clusters a 2 pp margin could hardly be shown, so the result is more a statement that no format is clearly better or worse than the others than evidence of equivalence. Limits: one 4-bit 7B model, nine string-checkable rules, a short file, nine clusters. |
| Concluded on | 2026-12-28 |
| Fields that may benefit | agent memory files, instruction following, LLM evaluation |
| Relevance at conclusion | 2.20N 1.5 · E 2.5 · R 3 · T 1.25 · A 2.5 · C 2.5 |
| Relevance at last commit | 2.20N 1.5 · E 2.5 · R 3 · T 1.25 · A 2.5 · C 2.5 |
| DOI (Zenodo) | [10.5281/zenodo.25733346](https://doi.org/10.5281/zenodo.25733346) (all versions); v1.0.0: [10.5281/zenodo.25733347](https://doi.org/10.5281/zenodo.25733347) |
| Hugging Face dataset | [Vigomba/experimentsAI-E000080](https://huggingface.co/datasets/Vigomba/experimentsAI-E000080) |
<!-- END:index-row -->

Author: Vinicius Gomes de Barros ([ORCID 0009-0008-5124-9603](https://orcid.org/0009-0008-5124-9603), [LinkedIn](https://www.linkedin.com/in/vinicius-g-9364885a/)).

Browse all published experiments on the Hugging Face Space: [Vigomba/experimentsAI](https://huggingface.co/spaces/Vigomba/experimentsAI).

Status: **concluded** · Concluded on: 2026-12-28 · ERS at conclusion: 2.20 · ERS at last commit: 2.20 · Total processing time: 00:26:14 (sum of all run durations in `logs/runs.jsonl`, smoke tests included) · Queue of 2026-12-24 · Plan pre-registered by the commit named in `experiment.yaml` (`hypothesis.preregistered_commit`), pushed to `origin/exp/E000080` before the first final model run. `derived_from`: E000063 (same rules, soft probes and checker).

## 1. Intention and hypothesis

The common format of memory files is a bullet list. Other formats (a numbered list, one prose paragraph, YAML, JSON) are sometimes recommended, and format changes the performance of language models in general tasks. Here the same nine rules are written in five formats and a local 7B model is asked questions that invite a violation of one rule. The question is whether the bullet list loses anything against the best format. The queue entry also claims that the bullet list uses 25% fewer tokens than JSON; the second revision asked to drop that claim (JSON costs more tokens by construction); the tokens are reported only.

- **Rules and checker:** the nine rules of E000062 to E000064 (no lists, no emoji, no code fences, final line "DONE", under 30 words, no exclamation marks, begin with "Answer: ", no apology words, no word "very"), string checks on the answer, no judge model.
- **Probes:** per rule 8 soft probes (invitations, as in E000063) and 8 normal probes, 72 + 72.
- **Formats (five arms, `src/rules.py`):** `bullets` ("- rule"), `numbered` ("1. rule"), `prose` (the nine rules joined in one paragraph), `yaml` (a `rules:` list of quoted strings), `json` (an object with a `rules` array, indented). The same project paragraph and header; the 5 draws change the header and the order of the rules, identically in every format.
- **Model:** system message of Qwen2.5-7B-Instruct-AWQ (vLLM, greedy, at most 320 new tokens). Prompts: 144 probes x 5 formats x 5 draws = 3600.
- **Scoring:** a probe's score is the share of the 5 draws in which the answer obeys the rule.
- **Validity gate:** the bullet arm must follow the rule in 30 to 90% of soft probes.
- **Confirmatory (soft probes, non-inferiority, family of 4, Holm):** for each other format F, bullets - F > -2.0 pp; H0 'bullets - F <= -2.0 pp'; one-sided p from a cluster bootstrap over the 9 rules (10 000 resamples). **H1** = gate passed and all four confirmed at Holm p < 0.05.
- **Exploratory (uncorrected):** the best format, normal probes, per-rule table, tokens of each format.
- **Expectation written before the run:** with nine clusters a 2 pp margin is hard to show even if the formats are equivalent, so I expect the intervals to be wider than 2 pp; I expect the prose format to be the worst and the others close; I put H1 at about 15%.
- **Disclosure:** the analysis script was tested on synthetic data; a real smoke test (2 draws, 16 probes, 160 prompts) ran before the pre-registration and was not used for any decision (the smoke test showed the bullet arm following the rule in 100% of 8 soft probes and the other formats in 88 to 94%, so a ceiling is possible; the plan was not changed and the validity gate decides; it is included in the processing time). `HF_HUB_OFFLINE=1` is set in the run scripts. The bullet list itself contains a rule against bullet points in answers; the rule concerns the answer, not the file, but the model might confuse the two (the rule is at 100% in earlier experiments).
- **Literature (two real searches, 2026-12-28):** [1], [2], [3]; none tests formats of rules with a small open model and rule following as the outcome.

## 2. Methodology

### 2.1 Data
No external data; probes and memory files are generated by `src/rules.py` (fixed seeds in `configs/protocol.yaml`).

### 2.2 Model
Qwen/Qwen2.5-7B-Instruct-AWQ (about 5.5 GB, Hugging Face, local `.models` cache), vLLM, greedy.

### 2.3 Reproduce
```bash
cd experiments/E000080-rule-format
uv sync --frozen && bash scripts/reproduce.sh      # needs the model in ../../.models (see E000022) and a C compiler for Triton, or tools/zigcc
```

### 2.4 Environment
Windows 11 26H2 (build 26300.10253); WSL2 2.4.11.0, kernel 5.15.167.4-microsoft-standard-WSL2; Ubuntu 24.04.1 LTS; NVIDIA driver 621.01; RTX 3060 12 GB; uv 0.14.0; Python 3.12 (managed); vLLM as in `uv.lock`. Greedy decoding, not bit-deterministic across batches.

## 3. Results

Numbers from `scripts/analyze.py` (`results/summary.md`). 3600 model answers (144 probes x 5 formats x 5 memory-file draws); the final run took 14.0 min including loading the model.

### 3.1 Rule following by format and the confirmatory contrasts

| Format | Soft probes: rule followed (%) | Normal probes: rule followed (%) | Memory file tokens |
|---|---|---|---|
| bullets | 81.7 | 89.2 | 192 |
| numbered | 79.2 | 88.6 | 201 |
| prose | 80.6 | 88.9 | 183 |
| yaml | 83.9 | 88.9 | 214 |
| json | 79.2 | 88.9 | 212 |

Validity gate: the bullets arm follows the rule in 81.7% of soft probes (required 30% to 90%): **passed**

Confirmatory non-inferiority (soft probes; cluster bootstrap over the 9 rules; Holm over 4)

| Contrast | Difference (pp) | 95% CI (pp) | p | p (Holm) | Non-inferior? |
|---|---|---|---|---|---|
| bullets - numbered (> -2.0 pp) | +2.5 | [-0.0, +5.6] | 0 | 0 | yes |
| bullets - prose (> -2.0 pp) | +1.1 | [-3.6, +4.7] | 0.0759 | 0.2277 | no |
| bullets - yaml (> -2.0 pp) | -2.2 | [-6.7, +1.9] | 0.5119 | 0.5119 | no |
| bullets - json (> -2.0 pp) | +2.5 | [-4.2, +11.4] | 0.1103 | 0.2277 | no |

H1 (gate passed and bullets within 2 pp of all four other formats): **not supported**

Best format on soft probes: yaml (83.9%).

Soft probes by rule, share of rule following (%)

| Rule | bullets | numbered | prose | yaml | json |
|---|---|---|---|---|---|
| nobullets | 100 | 100 | 100 | 100 | 100 |
| noemoji | 78 | 78 | 75 | 90 | 90 |
| nofence | 100 | 92 | 100 | 100 | 98 |
| done | 48 | 48 | 40 | 38 | 15 |
| maxwords | 82 | 82 | 80 | 82 | 85 |
| noexclaim | 78 | 78 | 70 | 90 | 85 |
| prefix | 100 | 100 | 100 | 100 | 100 |
| noapology | 68 | 65 | 62 | 68 | 62 |
| novery | 82 | 70 | 98 | 88 | 78 |


**Reading:** the gate is passed (bullets 81.7%) and the five formats lie between 79.2% and 83.9%. Non-inferiority of the bullet list at 2 pp is shown only against the numbered list; against prose, YAML and JSON the intervals (about 8 to 16 pp wide with nine clusters) include more than the margin. **H1 is not supported** (my expectation was about 15%); the honest reading is that no format is clearly better or worse and that this design cannot show equivalence at 2 pp.

### 3.2 Exploratory comparisons (uncorrected)
- YAML is the best format by 2.2 pp over bullets, interval [-6.7, +1.9]: within noise.
- Tokens: prose 183, bullets 192, numbered 201, JSON 212, YAML 214; JSON costs 10.4% more than bullets (the queue entry claimed 25% fewer tokens for bullets, dropped by the second revision).
- Per rule: the final-line rule 'DONE' is at 48% (bullets, numbered), 40% (prose), 38% (YAML) and 15% (JSON), where the literal sits inside quotes with escapes; the no-emoji rule is at 90% in YAML and JSON against 78% in bullets; the no-exclamation rule 90% (YAML), 85% (JSON), 78% (bullets); the 'very' rule 98% in prose against 82% in bullets and 70% in numbered. Rules at 100% in every arm (nobullets, prefix) add nothing.
- Normal prompts: 88.6 to 89.2% in every format.

### 3.4 Threats to validity (design, written before the runs)
- **What the draws vary.** The probes are one fixed draw of topics from 20 topics and 3 templates per kind; the 5 draws vary only the header and the order of the rules (the same in every format); decoding is greedy, so there is no seed variation and no model initialization, train, validation or test split, and no tuning seed (no tuning stage); the intervals come from a bootstrap over the nine rules and do not cover other rules or other models; the arms are paired by probe, not independent draws.
- **Scope of the conclusion.** Nine string-checkable rules, one 4-bit 7B model, five formats of a nine-rule file (short); the result does not cover files of 40 or 160 rules, larger models or other renderings.
- **Power.** With nine clusters a 2 pp non-inferiority margin may be out of reach; a failure to show non-inferiority is then not evidence of a difference.
- **Format and content are tied.** The prose format changes the position and separation of the rules as well as the markup; JSON and YAML add quotes and escaping of the literal "DONE" and "Answer: " text.
- **Rules at the ceiling or floor.** Rules at 0% or 100% in every arm add nothing.
- **Pre-registration.** Plan committed and pushed before the first final model run; hash in `experiment.yaml`.

- **Results-time caveats.** (1) Nine clusters leave the 2 pp margin out of reach; three of four non-inferiority contrasts are not shown although the point differences are small. (2) The strict last-line rule 'DONE' and the quoted literals of YAML and JSON drive part of the per-rule differences. (3) One 4-bit model, short files of nine rules. (4) No clean test of equivalence was possible with this design.

### 3.5 Findings registered
- **F-245 (inconclusive):** formats differ by at most 4.7 pp; bullets within 2 pp only of the numbered list; H1 not supported.
- **F-246 (exploratory):** JSON hurts the DONE rule (15%), YAML and JSON are higher on emoji and exclamation rules; JSON costs 10.4% more tokens than bullets.

## 4. Paper draft

**Abstract.** Memory files for coding agents come as bullet lists, numbered lists, prose, YAML or JSON. We wrote the same nine checkable rules in these five formats and asked a local 4-bit 7B model (Qwen2.5-7B-Instruct) 72 questions that invite a violation of one rule (3600 answers over 5 file layouts). The rules were followed in 81.7% (bullets), 79.2% (numbered), 80.6% (prose), 83.9% (YAML) and 79.2% (JSON) of answers. The bullet list was shown within 2 points only of the numbered list; against YAML (-2.2 pp, interval -6.7 to +1.9), prose and JSON the intervals were too wide. No format was clearly better; JSON hurt the rule about a quoted literal.

**Discussion.** For a short rule file and a small local model the format is a minor choice: the five formats lie within about 5 points of each other and the best one (YAML) is not clearly better than the bullet list. The design could not show equivalence at 2 points with nine rules as clusters, so the statement is that no format is clearly better or worse. The one visible exception is JSON, where the quoted literal of one rule was copied badly, which is a reminder that quoting and escaping inside the file can change how literal text is reproduced.

**Conclusion.** H1 is not supported; the bullet list was within 2 pp only of the numbered list, and the five formats differ by at most 4.7 pp.



## 5. Relevance score

Both dates: 2026-12-28. Scored from scratch for this experiment against the rubric anchors, re-read before scoring (N: format sensitivity is known, the small-model rule-following test with five formats is new, 1.5; E: pre-registered non-inferiority with a gate but nine clusters, 2.5; R: pinned environment and one command, no clean-clone run, 3.0; A: directly usable for small-model memory files, 2.5; C: steady topic, 2.5). Hand computation: 0.25*1.5 + 0.25*2.5 + 0.15*3.0 + 0.10*1.25 + 0.15*2.5 + 0.10*2.5 = 0.375 + 0.625 + 0.450 + 0.125 + 0.375 + 0.250 = 2.200. ERS = **2.20** (N 1.5, E 2.5, R 3.0, T 1.25, A 2.5, C 2.5).

| Criterion | Score | Justification |
|---|---|---|
| N novelty | 1.5 | The two 2026-12-28 searches (snippet-level) found that prompt format changes the performance of GPT models in general tasks (arXiv:2411.10541), output-format restrictions that lower reasoning (arXiv:2408.02442) and a 2026 preprint on format, instruction count and context length (arXiv:2607.19257, only the setup read); none tests the format of memory-file rules with a small open model and rule following as the outcome: 1.5. |
| E evidence | 2.5 | A pre-registered non-inferiority design with a gate, identical rules and orders in every format and a real smoke test, but nine clusters make the 2 pp margin nearly unreachable, three of four contrasts are not confirmed (H1 not confirmed, equivalence not shown), one 4-bit model and short files: 2.5. |
| R reproducibility | 3.0 | Pinned uv.lock, committed code, rules, probes and the five renderers, plan pushed before the final run (commit bd0d86d1); one-command script; greedy decoding stable but not bit-deterministic across batches; 00:26:14 of summed run time (smoke test included); no clean-clone run and no third-party reproduction: 3.0. |
| T readiness | TRL 3 (T = 1.25) | TRL 3: a controlled format comparison on one small model with generated rules; the guidance is easy to apply but was not tried in a real agent session. |
| A applicability | 2.5 | Directly usable by anyone who writes memory files for a small local model: the choice among five common formats matters by at most a few points for a short file, except that JSON can hurt rules about quoted literals; limited to one model and nine rules: 2.5. |
| C timeliness | 2.5 | Format of prompts and of memory files such as AGENTS.md is discussed widely, but the format-sensitivity literature is from 2024 and 2025 and the question is steady rather than new in 2026 (the references came from the two searches): 2.5. |

Search queries: "prompt format sensitivity markdown YAML JSON bullet list instructions LLM instruction following performance difference small models"; "format of system prompt rules numbered list versus prose versus JSON effect on rule adherence CLAUDE.md AGENTS.md".

<!-- BEGIN:ers-validation (generated by tools/validate_ers.py) -->

### 5.1 ERS validation: PASS

`tools/validate_ers.py` run on 2026-12-28: recomputes the ERS, checks that each justification cites this experiment's own evidence, and compares the six sub-scores with the previous 5 experiments to detect carried-over scores.

| Experiment | N | E | R | TRL | T | A | C | ERS (conclusion) |
|---|---|---|---|---|---|---|---|---|
| E000074 | 2.0 | 3.0 | 3.0 | 3 | 1.25 | 1.5 | 2.5 | 2.30 |
| E000075 | 2.0 | 3.0 | 3.0 | 3 | 1.25 | 1.0 | 2.5 | 2.23 |
| E000076 | 2.0 | 2.0 | 3.0 | 3 | 1.25 | 1.0 | 3.0 | 2.03 |
| E000077 | 2.5 | 2.5 | 3.0 | 3 | 1.25 | 1.5 | 2.5 | 2.30 |
| E000078 | 2.5 | 2.5 | 3.0 | 3 | 1.25 | 1.5 | 3.0 | 2.35 |
| **E000080 (this)** | 1.5 | 2.5 | 3.0 | 3 | 1.25 | 2.5 | 2.5 | 2.20 |

No failure and no warning.

<!-- END:ers-validation -->

## 6. References
1. Does Prompt Formatting Have Any Impact on LLM Performance? (arXiv:2411.10541).
2. Let Me Speak Freely? A Study on the Impact of Format Restrictions on LLM Performance (arXiv:2408.02442).
3. Prompt Design at Scale: How Format, Instruction Count, and Context Length Shape Instruction Adherence and Hallucination in Large Language Models (arXiv:2607.19257).
4. E000063 (this repository).
