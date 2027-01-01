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

## How they fit together

Both improve an agent without changing model weights, and both rely on trustworthy feedback. Our question comes one step earlier: which successes are safe to learn from?
