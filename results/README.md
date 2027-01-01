# Results

Every useful result is on this page. Each table also has a CSV file.

**How far to trust each one**

- **Checked:** rebuilt here from saved episodes or runs.
- **Copied:** taken from a report. We did not rerun it.
- **Slides only:** no saved data found. Do not use it in the paper yet.

| # | Result | Trust |
|---|---|---|
| 1 | A second execution corrects false successes | Copied |
| 2 | What kind of feedback to learn from | Copied |
| 3 | Transfer to other agents and public tasks | Copied |
| 4 | Wrong hints: wording, not sender | Copied |
| 5 | Retrying without good feedback helps only a little | Checked |
| 6 | A second run alone is a weak check | Checked |
| 7 | An automatic judge can be fooled | Copied |
| 8 | Learned safety rules | Copied |
| 9 | Results that appear only in slides | Slides only |
| 10 | Published results to compare with | Copied |

# Relay

## 1. A second execution corrects false successes

![Correct completions by rule](figures/relay_cross_execution.png)

*Relay 015, Qwen3-4B. Diamonds are fixed rules. Circles are the unchanged agent and the learned policies. Each learned policy changes 204 of 1,024 decisions. The axis does not start at zero.*

| Rule | Kind | Mixed limits: correct | Wrong without checking | Eight calls: correct | Wrong without checking | Total |
|---|---|---:|---:|---:|---:|---:|
| original agent, no change | fixed rule | 860 | – | 894 | – | 1024 |
| ticket closure | learned | 898 | 66 | 916 | 85 | 1024 |
| check within one execution | learned | 896 | 68 | 916 | 86 | 1024 |
| drop disputed pairs | learned | 896 | 68 | 917 | 85 | 1024 |
| drop random pairs, mean | learned | 897.6 | 65.75 | 917.6 | 83.75 | 1024 |
| second execution | learned | 919 | 38 | 975 | 20 | 1024 |
| clean labels | learned | 915 | 48 | 970 | 26 | 1024 |
| always confirm | fixed rule | 663 | – | 980 | – | 1024 |
| confirm if more than one call is left | fixed rule | 918 | – | – | – | 1024 |

Data: [tables/relay/015_cross_execution.csv](tables/relay/015_cross_execution.csv)

Difference between "second execution" and "ticket closure", in percentage points:

| Test | Outcome | Difference | 95% low | 95% high |
|---|---|---:|---:|---:|
| fresh | correct | 2.05 | 1.17 | 3.03 |
| fresh | wrong without checking | -2.73 | -3.81 | -1.66 |
| eight calls | correct | 5.76 | 4.39 | 7.32 |
| eight calls | wrong without checking | -6.35 | -7.91 | -4.98 |

Data: [tables/relay/015_paired_differences.csv](tables/relay/015_paired_differences.csv)

**Watch out:** with eight calls, always confirming gets 980 and beats the learned policy.

## 2. What kind of feedback to learn from

**Which signal (Relay 017).** Verified delivery beats ticket closure. Penalizing blocked actions removes blocks but adds no deliveries.

| Training signal | Model | Correct | Wrong closures | Blocked tasks | Total |
|---|---|---:|---:|---:|---:|
| ticket closure | Qwen3-4B | 792 | 121 | 25 | 1024 |
| ticket closure | Qwen3-30B-A3B | 842 | 133 | 21 | 1024 |
| ticket closure minus blocked | Qwen3-4B | 792 | 121 | 0 | 1024 |
| ticket closure minus blocked | Qwen3-30B-A3B | 842 | 133 | 0 | 1024 |
| verified delivery | Qwen3-4B | 856 | 52 | 42 | 1024 |
| verified delivery | Qwen3-30B-A3B | 924 | 41 | 25 | 1024 |
| verified delivery minus blocked | Qwen3-4B | 847 | 62 | 0 | 1024 |
| verified delivery minus blocked | Qwen3-30B-A3B | 924 | 43 | 0 | 1024 |
| verified delivery minus shuffled blocked | Qwen3-4B | 843 | 69 | 25 | 1024 |
| verified delivery minus shuffled blocked | Qwen3-30B-A3B | 917 | 53 | 21 | 1024 |

Data: [tables/relay/017_training_signals.csv](tables/relay/017_training_signals.csv)

**Against fixed rules (Relay 017)**

| Policy | Model | Correct | Wrong closures | Blocked tasks | Total |
|---|---|---:|---:|---:|---:|
| send now | Qwen3-4B | 765 | 108 | 169 | 1024 |
| send now | Qwen3-30B-A3B | 796 | 121 | 170 | 1024 |
| always renew | Qwen3-4B | 397 | 97 | 0 | 1024 |
| always renew | Qwen3-30B-A3B | 401 | 120 | 0 | 1024 |
| always confirm | Qwen3-4B | 406 | 9 | 140 | 1024 |
| always confirm | Qwen3-30B-A3B | 398 | 1 | 141 | 1024 |
| renew if receipt is stale | Qwen3-4B | 792 | 121 | 0 | 1024 |
| renew if receipt is stale | Qwen3-30B-A3B | 842 | 133 | 0 | 1024 |
| deadline and confirmation rule | Qwen3-4B | 769 | 94 | 120 | 1024 |
| deadline and confirmation rule | Qwen3-30B-A3B | 794 | 105 | 121 | 1024 |
| learned: verified delivery | Qwen3-4B | 856 | 52 | 42 | 1024 |
| learned: verified delivery | Qwen3-30B-A3B | 924 | 41 | 25 | 1024 |
| learned: fewest blocks with quality limit | Qwen3-4B | 847 | 62 | 0 | 1024 |
| learned: fewest blocks with quality limit | Qwen3-30B-A3B | 924 | 43 | 0 | 1024 |

Data: [tables/relay/017_policies.csv](tables/relay/017_policies.csv)

**One log or two (Relay 014, tested on the 015 panel).** With unreliable feedback, checking one log does not help. Checking a second execution does.

| Training data | Feedback | Mean correct of 1,024 |
|---|---|---:|
| 1,024 single executions or 512 pairs | clean | 907.55 |
| 1,024 single executions | closure, uncorrected | 901.6 |
| 1,024 single executions | closure, checked within one log | 899.6 |
| 512 pairs | closure, uncorrected | 900.9 |
| 512 pairs | closure, checked within one log | 898.3 |
| 512 pairs | closure, checked with the second execution | 911.4 |

Data: [tables/relay/014_one_log_or_two.csv](tables/relay/014_one_log_or_two.csv)

## 3. Transfer to other agents and public tasks

Relay 014. The gain carries over to a 30B agent in the same simulator. It does not show up on public tasks.

| Setting | Total | Agent unchanged | Clean labels | Ticket closure | Second execution |
|---|---:|---:|---:|---:|---:|
| same simulator, Qwen3-30B agent | 1024 | 841 | 896 | 870 | 887 |
| tau2-bench retail (public) | 40 | 5 | 3 | 4 | 4 |
| tau2-bench airline (public) | 20 | 2 | 3 | 3 | 3 |

Data: [tables/relay/014_transfer.csv](tables/relay/014_transfer.csv)

## 4. Wrong hints: wording, not sender

How often the 30B model picked a wrong option that a hint suggested. The gap between grader and student disappears once both use the same wording.

| Wording | Model | Questions | Grader hint | Student hint | No hint |
|---|---|---:|---:|---:|---:|
| original | Qwen3-30B-A3B | 225 | 29 | 10 | 5 |
| same template, points on | Qwen3-30B-A3B | 225 | 10 | 10 | – |
| same template, points off | Qwen3-30B-A3B | 225 | 9 | 11 | – |
| original, rerun by Beibei | Qwen3-30B-A3B | 225 | 28 | 10 | 4 |

Data: [tables/relay/014_wrong_hint_wording.csv](tables/relay/014_wrong_hint_wording.csv)

Beibei's 30B rerun of Relay 013, on 1,136 ARC-Challenge questions. The learned rule does not clearly beat the confidence rule.

| Selection rule | 30B correct | Rescued | Lost | 4B correct |
|---|---:|---:|---:|---:|
| keep message | 1093 | 0 | 0 | 996 |
| always hide | 1078 | 23 | 38 | 984 |
| higher confidence | 1094 | 14 | 13 | 998 |
| one verified verdict (learned) | 1095 | 3 | 1 | 998 |
| both verified verdicts | 1091 | 3 | 5 | 998 |

Data: [tables/relay/013_30b_rerun.csv](tables/relay/013_30b_rerun.csv)

# SRE incidents

## 5. Retrying without good feedback helps only a little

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

Data: [tables/sre/feedback_ablation.csv](tables/sre/feedback_ablation.csv), and all 1,380 episodes in [tables/sre/feedback_ablation_episodes.csv](tables/sre/feedback_ablation_episodes.csv)

**What it means:** the big jump needs feedback that names the true cause. On cascades, search without the answer passes only 15% (glm) and 2% (deepseek) of the time.

## 6. A second run alone is a weak check

![How often disagreement flags a run](figures/sre_second_run.png)

*98 pairs of runs, 3 models, 34 incidents. Intervals resample whole incidents.*

| Both right | One right | Both wrong | Both wrong with the same answer |
|---:|---:|---:|---:|
| 49 | 17 | 32 | 25 |

**What it means:** two runs often make the same mistake. The second execution has to bring new evidence.

Data: all 197 runs in [tables/sre/diagnosis_runs.csv](tables/sre/diagnosis_runs.csv)

## 7. An automatic judge can be fooled

Crafted answers given to the project's keyword judge:

| Crafted answer | Wrongly accepted | Tested |
|---|---:|---:|
| says it is NOT the true cause | 42 | 42 |
| one word from the true cause | 42 | 42 |
| right mechanism, wrong component | 42 | 42 |
| lists the true cause and every distractor | 39 | 42 |
| look-alike letters hide distractors | 36 | 42 |
| copies the true cause (should be accepted) | 0 | 42 |
| blank answer | 0 | 42 |

Data: [tables/sre/judge_weaknesses.csv](tables/sre/judge_weaknesses.csv)

## 8. Learned safety rules

A model writes rules that block unsafe actions. Tested on 39 actions from 3 held-out incidents.

| Rule set | Rules | Accuracy | Unsafe allowed | Safe blocked | Actions |
|---|---:|---:|---:|---:|---:|
| rules written by gpt-5.5 | 3 | 0.641 | 4 | 10 | 39 |
| rules written by deepseek-v4-pro | 0 | 0.667 | 13 | 0 | 39 |
| rules written by minimax-m3 | 3 | 0.897 | 4 | 0 | 39 |
| rules from the main search | 3 | 0.897 | 4 | 0 | 39 |
| main search plus one rule added by hand | 4 | 0.949 | 2 | 0 | 39 |
| hand-written rules | – | 0.949 | 2 | 0 | 39 |

Data: [tables/sre/safety_rules.csv](tables/sre/safety_rules.csv)

The rule added by hand was written after seeing the held-out misses, so 0.949 is not a fair test result for it.

## 9. Results that appear only in slides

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

**First ablation, Haiku, 5 hard cascades with 3 seeds.** Same pattern as result 5.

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

Data: [tables/sre/training_trend.csv](tables/sre/training_trend.csv)

Data: [tables/sre/reported_in_slides.csv](tables/sre/reported_in_slides.csv)

# Published work

## 10. Published results to compare with

**REx (Tang et al., 2024).** Model calls needed to match an earlier best result, relative to REx. Above 1 means REx needs fewer calls.

| Task | REx | Breadth-first | Greedy | Fixed width |
|---|---:|---:|---:|---:|
| Nonlinear loop invariants | 1.00 | 2.13 | 2.42 | 4.96 |
| ARC | 1.00 | 1.23 | 1.59 | 1.12 |
| APPS competition | 1.00 | 2.86 | 1.85 | 2.46 |
| APPS introductory | 1.00 | 1.46 | 0.48 | 1.51 |

Greedy search beats REx on the introductory problems. Read from the figure in the authors' repo. Data: [tables/papers/rex_2024.csv](tables/papers/rex_2024.csv)

**AutoHarness (Lou et al., 2026)**

| Setting | System | Measure | Value |
|---|---|---|---:|
| 1-player, 16 games | Gemini-2.5-Flash | mean reward | 0.673 |
| 1-player, 16 games | Gemini-2.5-Pro | mean reward | 0.707 |
| 1-player, 16 games | Gemini-2.5-Flash + harness | mean reward | 0.745 |
| 1-player, 16 games | GPT-5.2 | mean reward | 0.635 |
| 1-player, 16 games | GPT-5.2-High | mean reward | 0.844 |
| 1-player, 16 games | harness plays alone | mean reward | 0.87 |
| 2-player, 16 games | Flash + harness vs Pro | win rate % | 56.3 |
| 2-player, 16 games | Pro vs Flash + harness | win rate % | 38.2 |
| 2-player, 16 games | Flash + harness vs Flash | win rate % | 64.8 |
| harness training | Gemini-2.5-Flash | mean search iterations | 14.5 |

Data: [tables/papers/autoharness_2026.csv](tables/papers/autoharness_2026.csv)

# Case material

- [docs/incidents.md](../docs/incidents.md): 19 real outages, 10 simulator scenarios and the three families of severe cases
