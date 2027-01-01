# External material

Copied files are unchanged. Licenses sit next to the files.

| Folder | From | Commit | License |
|---|---|---|---|
| sre/diagnosis_runs | [opensre-incident-trajectories](https://huggingface.co/datasets/quantranger/opensre-incident-trajectories) | b6fa7eb | Apache-2.0 |
| sre/feedback_ablation | [infra-ops-agent](https://github.com/ashishranjan2404/infra-ops-agent/tree/rex-vertical-slice), branch rex-vertical-slice, tasks A1, A2, D13 | 493d849 | MIT |
| sre/simulator | [Wenjix/SRE-Degrees](https://github.com/Wenjix/SRE-Degrees), folder rl-env | 7a5ea52 | MIT |
| sre/severe_cases | [bei-bei-wang/InfrA](https://github.com/bei-bei-wang/InfrA) | 33505cb | None stated. Beibei's own repo. |
| rex | [haotang1995/REx](https://github.com/haotang1995/REx), file acr/scheduler/rex.py | 371e879 | MIT |

judge_probe_results.json was named probe_results.json in the original.

## Looked at, not copied

- **Websites, dashboards, audio and cloud setup scripts** in the two SRE repos: not needed for the paper.
- **The 150,000 scripted incidents** linked from infra-ops-agent: generated from templates. We regenerated 15,000 and every one succeeds, so there are no false successes to study.
- **The slides** ([deck](https://docs.google.com/presentation/d/1ddZRiSR7LuaOdduseHVj-0rukcP2C_WkyHxSnGzYh5g/edit), [backup deck](https://docs.google.com/presentation/d/1IjH_6CuvG0h5ptQowDEx7zH0t6uBUtlNYckYDoN2DaI/edit), [Gamma](https://gamma.app/docs/SRE-Degrees-j03uabm890u358h)): their results are copied into [results/](../results/README.md), section 9.
