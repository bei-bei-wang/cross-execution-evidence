# Study 008. What do REx and AutoHarness report?

**Status:** Done, copied from papers

**Answer so far:** Both improve an agent without changing weights, and both rely on feedback they can trust.

## Results

**REx (Tang et al., 2024).** Model calls needed to match an earlier best result, relative to REx. Above 1 means REx needs fewer calls.

| Task | REx | Breadth-first | Greedy | Fixed width |
|---|---:|---:|---:|---:|
| Nonlinear loop invariants | 1.00 | 2.13 | 2.42 | 4.96 |
| ARC | 1.00 | 1.23 | 1.59 | 1.12 |
| APPS competition | 1.00 | 2.86 | 1.85 | 2.46 |
| APPS introductory | 1.00 | 1.46 | 0.48 | 1.51 |

Greedy search beats REx on the introductory problems. Read from the figure in the authors' repo. Data: [tables/rex_2024.csv](tables/rex_2024.csv)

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

Data: [tables/autoharness_2026.csv](tables/autoharness_2026.csv)

See [docs/related_work.md](../../docs/related_work.md) for how they differ from us.

## Source files

Unchanged copies in [rex/](rex/). From [haotang1995/REx](https://github.com/haotang1995/REx), file acr/scheduler/rex.py, commit 371e879. License: MIT
