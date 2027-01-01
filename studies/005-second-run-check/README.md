# Study 005. Does a second run alone expose a wrong diagnosis?

**Status:** Done, checked here

**Answer so far:** Only partly. Two runs often repeat the same mistake.

## Results

![How often disagreement flags a run](figures/sre_second_run.png)

*98 pairs of runs, 3 models, 34 incidents. Intervals resample whole incidents.*

| Both right | One right | Both wrong | Both wrong with the same answer |
|---:|---:|---:|---:|
| 49 | 17 | 32 | 25 |

**What it means:** two runs often make the same mistake. The second execution has to bring new evidence.

Data: all 197 runs in [tables/diagnosis_runs.csv](tables/diagnosis_runs.csv)

## What this means for the paper

If we flag a run whenever its partner disagrees:

- it catches 31 of 81 wrong runs (38%)
- it wrongly flags 17 of 115 right runs (15%)

**Why this matters.** Two runs often repeat the same mistake, so agreement is not proof. In Relay 015 the second run brought back a new fact, the customer's actual request. The paper should say that the second execution must add **evidence**, not just another opinion.

**Limits.** Small sample, chosen after seeing the data. In 18 of the 19 real incidents, the evidence files contain the text "ROOT CAUSE" or "SMOKING GUN", which may give the answer away.

## The incidents

The 19 real outages behind part of these runs are described in [incidents.md](incidents.md).

## Source files

Unchanged copies in [source/](source/). From [opensre-incident-trajectories](https://huggingface.co/datasets/quantranger/opensre-incident-trajectories), commit b6fa7eb. License: Apache-2.0

## Rebuild

Run from the top folder of the repo. Saved output is in [logs/](logs/).

```
pip install matplotlib pyyaml
python3 studies/005-second-run-check/make_figure.py
python3 studies/005-second-run-check/second_execution.py
```
