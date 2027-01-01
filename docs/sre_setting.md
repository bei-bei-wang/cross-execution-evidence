# SRE incidents as a second setting

The source project is a hackathon project by Wenjie, Ashish and Beibei (June 2026). An agent reads alerts, logs and metrics, then names the root cause of an outage and picks a fix.

**Short version.** This material supports the motivation: what the feedback says matters more than trying again. It does not yet test our main claim, because no experiment here uses a second execution to correct feedback for learning.

## 1. Retrying without good feedback helps only a little

Source: saved summaries in external/sre/feedback_ablation. The table is rebuilt by analysis/sre_feedback_table.py.

Share of episodes that pass, with a reward of at least 0.8:

| Condition | glm-5p2, 42 incidents | deepseek-v4-pro, 30 incidents |
|---|---:|---:|
| One attempt | 0.230 | 0.240 |
| Best of several attempts | 0.341 | 0.307 |
| Realistic retry | 0.349 | 0.313 |
| REx search, answer hidden | 0.333 | 0.287 |
| REx search, **answer shown in feedback** | **0.897** | **0.893** |

There are 126 episodes per cell for glm-5p2 and 150 for deepseek-v4-pro.

**How to read it.** With the answer hidden, search does about as well as plain retries. Nearly all of the extra gain comes from feedback that names the true root cause. So 0.90 is not evidence of self-improvement.

**Limits.** The saved files include every episode reward, but the 42 incident files are not in the branch, so we cannot rerun this yet. All tables and figures are in [results/](../results/README.md).

## 2. An automatic judge can accept wrong diagnoses

The project tested its keyword judge with crafted answers on 42 incidents. Examples: "this is NOT a memory leak" was accepted every time, and so was the right mechanism on the wrong component. Naming the true cause together with every distractor was accepted 92.9% of the time.

This is a concrete case of imperfect feedback. The answers were written by hand, so it does not show that a trained agent would do this.

## 3. Does a second run expose a wrong diagnosis? Only partly

New exploratory check on 197 saved runs: 3 models, 34 incidents, 98 pairs of runs by the same model on the same incident. Code: analysis/sre_second_execution.py.

| | Count |
|---|---:|
| Both runs right | 49 |
| One right, one wrong | 17 |
| Both wrong | 32 |
| ...of those, both gave the same wrong category | 25 |

If we flag a run whenever its partner disagrees:

- it catches 31 of 81 wrong runs (38%)
- it wrongly flags 17 of 115 right runs (15%)

**Why this matters.** Two runs often repeat the same mistake, so agreement is not proof. In Relay 015 the second run brought back a new fact, the customer's actual request. The paper should say that the second execution must add **evidence**, not just another opinion.

**Limits.** Small sample, chosen after seeing the data. In 18 of the 19 real incidents, the evidence files contain the text "ROOT CAUSE" or "SMOKING GUN", which may give the answer away.

## Known problems to fix before using this in the paper

1. **Answer text in the evidence** for 18 of 19 real incidents.
2. **The fix score is broken or too strict.** All 197 runs got 0 for it, so the published rewards mostly measure diagnosis.
3. **The simulator cannot produce a false success.** We tried every known fix tool on every node. In 7 scenarios the metrics never recovered while the root cause was still active. The other 3 cannot be scored because a metric is missing. See analysis/logs/sre_sim_check.txt.
4. **Scores differ between sources.** For example, Opus 4.8 is 0.499 in the backup deck, 0.585 on the synthetic incidents and 0.561 on the full dataset. Use the dataset, not the slides.
5. **Training results conflict.** Gamma reports a small GRPO gain (about 0.36 to 0.42). The backup deck and the later write-up call training flat. We should not claim a gain.

## What it would take to test our claim here

1. Add fixes that hide the symptom without removing the cause, such as a restart that clears the alert for a while.
2. Use "metrics recovered" as the weak signal and "root cause cleared" as the true outcome.
3. Let the second execution collect a new observation, such as checking again later.
4. Compare the same training signals as Relay 015, including an always-check rule.

The 60 cases in external/sre/severe_cases may help with step 1. Each one lists the alerting service, the true cause and several tempting wrong fixes. They are scripted examples, not model runs.
