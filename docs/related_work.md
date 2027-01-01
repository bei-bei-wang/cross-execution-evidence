# Related work

## REx: Code Repair with LLMs gives an Exploration-Exploitation Tradeoff

Tang et al., 2024. [Paper](https://arxiv.org/abs/2405.17503), [code](https://github.com/haotang1995/REx)

- **Idea:** when repairing a program, choose which earlier attempt to improve next. Thompson sampling balances the best attempt so far against less explored ones.
- **Feedback:** how many tests pass.
- **Result:** on competition problems, other search orders need 1.85 to 2.86 times as many model calls to match an earlier best result.
- **Difference from us:** REx takes the score as given. We ask what happens when the score itself is wrong.
- **Use:** a search baseline. A copy of the short scheduler is in [study 008](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/008-published-baselines/studies/008-published-baselines).

## AutoHarness: improving LLM agents by automatically synthesizing a code harness

Lou et al., Google DeepMind, 2026. [Paper](https://arxiv.org/abs/2603.03329)

- **Idea:** a model writes code around the agent that checks or proposes moves, then improves it from game feedback. It uses a tree with Thompson sampling.
- **Result:** on 16 one-player games, mean reward rises from 0.673 to 0.745 with the harness. The harness alone reaches 0.870.
- **Feedback:** the game engine says whether a move was legal, so this label can be trusted.
- **Difference from us:** in our setting the signal can say success when the outcome is wrong.
- **Use:** shows that a frozen model can improve through its harness when feedback is reliable. That makes reliability the natural next question.

## How REx and AutoHarness fit together

REx and AutoHarness improve an agent without changing model weights, and both rely on trustworthy feedback. Our question comes one step earlier: which successes are safe to learn from?

## Learning without labels, and learning safely

| Work | In one sentence | What changes | Open weakness (our reading) |
|---|---|---|---|
| [TTRL](https://arxiv.org/abs/2504.16084), Zuo et al., 2025 | Uses the majority answer as the reward when there are no labels. | Model weights | If most samples agree on the same wrong answer, that answer is rewarded. |
| [RHO](https://arxiv.org/abs/2606.05922), Pan et al., 2026 | The agent reruns hard past tasks, proposes harness edits and keeps the one it prefers. | Harness | The agent's own preference can be wrong. |
| [Soteria](https://arxiv.org/abs/2611.17880), He et al., 2026 | Checks a plan against formal rules first, then enforces the rules while it runs. | Nothing is learned | The rules must be right. The authors check and correct them by hand. |
| [SafeCoEvo](https://arxiv.org/abs/2609.36580), Cheng et al., 2026 | Updates a safety harness after every episode and a guard model more slowly. | Safety harness and guard weights. The main agent is frozen. | The guard is a model and can misjudge. Updates use official safety and task feedback, which may not exist elsewhere. |

- **RHO result to remember:** one round raises the SWE-Bench Pro pass rate from 59% to 78% without external grading, as reported by the authors.
- **Be fair to TTRL:** a wrong majority does not always teach the wrong thing. The paper reports that rewards can be mostly right even when the majority answer is often wrong, because scattered wrong answers still get a low reward. The problem is shared mistakes.

**How they connect to us.** TTRL and RHO both learn without labels, using the model's own judgment. TTRL updates weights and RHO updates the harness. Soteria enforces fixed rules, and SafeCoEvo lets the safety layer itself learn. We ask which successes an agent can trust enough to learn from. Agreement is not correctness, so we check against evidence from another run.

**Support for that last point:** in [study 005](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/005-second-run-check/studies/005-second-run-check), both runs were wrong in 32 of 98 pairs, and in 25 of those 32 they gave the same wrong category. That check is exploratory.
