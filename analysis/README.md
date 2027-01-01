# Analysis scripts

Run these from the top folder of the repo. The saved output of each script is in [logs/](logs/).

| Script | What it does | Reads | Needs |
|---|---|---|---|
| [make_figures.py](make_figures.py) | Draws the three figures in results/figures | results/tables | matplotlib |
| [sre_feedback_table.py](sre_feedback_table.py) | Rebuilds the pass rates for each kind of feedback | external/sre/feedback_ablation | nothing extra |
| [sre_second_execution.py](sre_second_execution.py) | Checks whether a second run exposes a wrong diagnosis | external/sre/diagnosis_runs | nothing extra |
| [sre_sim_check.py](sre_sim_check.py) | Checks whether the simulator can produce a false success | external/sre/simulator | PyYAML |

```
pip install matplotlib pyyaml
python3 analysis/make_figures.py
```
