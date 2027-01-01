# Study 004. Does trying again help without good feedback?

**Status:** Done, checked here

**Answer so far:** Only a little. The big gain needs feedback that names the true cause.

## Results

![Pass rate by feedback condition](figures/sre_feedback_ablation.png)

*An episode passes with a reward of at least 0.8. There are 3 attempts per incident for glm-5p2 and 5 for deepseek-v4-pro. Intervals resample whole incidents.*

| Condition | Model | Simple | Cascade | Novel | All |
|---|---|---:|---:|---:|---:|
| one attempt | glm-5p2 | 56% | 7% | 17% | 23% |
| one attempt | deepseek-v4-pro | 62% | 2% | 8% | 24% |
| best of several | glm-5p2 | 75% | 15% | 23% | 34% |
| best of several | deepseek-v4-pro | 74% | 8% | 10% | 31% |
| realistic retry | glm-5p2 | 69% | 20% | 23% | 35% |
| realistic retry | deepseek-v4-pro | 70% | 12% | 12% | 31% |
| REx, answer hidden | glm-5p2 | 72% | 15% | 23% | 33% |
| REx, answer hidden | deepseek-v4-pro | 74% | 2% | 10% | 29% |
| REx, answer shown | glm-5p2 | 89% | 85% | 100% | 90% |
| REx, answer shown | deepseek-v4-pro | 100% | 68% | 100% | 89% |

Data: [tables/feedback_ablation.csv](tables/feedback_ablation.csv), and all 1,380 episodes in [tables/feedback_ablation_episodes.csv](tables/feedback_ablation_episodes.csv)

**What it means:** the big jump needs feedback that names the true cause. On cascades, search without the answer passes only 15% (glm) and 2% (deepseek) of the time.

## How to read it

With the answer hidden, search does about as well as plain retries. Nearly all of the extra gain comes from feedback that names the true root cause. So 0.90 is not evidence of self-improvement.

## Limits

The saved files include every episode reward, but the 42 incident files are not in the source branch, so we cannot rerun this yet.

## Numbers that appear only in slides

Do not use these in the paper yet.

We found no saved data for most of these numbers.

**Diagnosis reward, 15 synthetic incidents.** Haiku and Opus match the saved runs. The other four are not in the dataset.

| Model | Mean reward |
|---|---:|
| gemma-4-31b | 0.387 |
| claude-haiku-4-5 | 0.428 |
| qwen3.7-plus | 0.467 |
| claude-opus-4-8 | 0.585 |
| glm-5.2 | 0.598 |
| minimax-m3 | 0.606 |

**REx with the answer in the feedback, 5 incidents**

| Model | One attempt | REx, answer shown |
|---|---:|---:|
| claude-haiku-4-5 | 0.63 | 0.86 |
| gpt-5.5 | 0.63 | 0.86 |
| gemini-3.1-pro | 0.75 | 0.86 |
| deepseek-v4-pro | 0.81 | 0.86 |
| claude-opus-4-8 | 0.81 | 0.86 |

**REx with the answer in the feedback, hard cascades**

| Model | One attempt | REx, answer shown |
|---|---:|---:|
| claude-haiku-4-5 | 0.215 | 0.675 |
| claude-opus-4-8 | 0.415 | 0.68 |
| gpt-5.5 | 0.19 | 0.68 |
| gemini-3.1-pro | 0.237 | 0.713 |
| deepseek-v4-pro | 0.19 | 0.59 |

**First ablation, Haiku, 5 hard cascades with 3 seeds.** Same pattern as the results above.

| Condition | Mean reward |
|---|---:|
| one attempt | 0.242 |
| best of several | 0.235 |
| realistic retry | 0.23 |
| REx, answer hidden | 0.25 |
| REx, answer shown | 0.687 |

**Training Qwen3-8B with GRPO.** Gamma reports about 0.36 to 0.42. The later write-up finds no clear gain:

| Run | Steps | Reward change | Slope per step | Verdict |
|---|---:|---:|---:|---|
| original v2 run | 15 | 0.0371 | 0.00174 | flat, within noise |
| later rerun | 9 | 0.026 | 0.0012 | flat, within noise |

Data: [tables/training_trend.csv](tables/training_trend.csv)

Data: [tables/reported_in_slides.csv](tables/reported_in_slides.csv)

## Source files

Unchanged copies in [source/](source/). From [infra-ops-agent](https://github.com/ashishranjan2404/infra-ops-agent/tree/rex-vertical-slice), branch rex-vertical-slice, tasks A1, A2, D13, commit 493d849. License: MIT

## Rebuild

Run from the top folder of the repo. Saved output is in [logs/](logs/).

```
pip install matplotlib pyyaml
python3 studies/004-retry-feedback/make_figure.py
python3 studies/004-retry-feedback/feedback_table.py
```
