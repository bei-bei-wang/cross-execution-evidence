# Correcting false successes with cross-rollout evidence for more reliable agents

Working repo for an ICML 2027 submission. Private. Draft, nothing here is final.

**In short.** Agents that learn from their own successes also learn from false ones. We use evidence from another rollout to remove them. In a simulated service desk, this raises correct completions and cuts unchecked errors.

**Question.** An agent is told "success" by a weak signal, such as a closed ticket or a passing sample test. Some of those successes are false. Can a second execution of the same request show which ones are false, and does removing them make the agent's next decisions better?

**Terms.** A rollout is one complete run of the agent on a request. We also call it an execution. Model weights stay frozen. Only the decision policy outside the model learns.

## Where things stand (Dec 31, 2026)

- **Supported in one simulator, and replicated on fresh requests from the same generator.** Correcting labels with a second execution raised correct completions from 898 to 919 of 1,024. Tasks done wrong without checking first fell from 66 to 38.
- **Not shown on public tasks.** On τ²-Bench the corrected and uncorrected policies tied.
- **Main threat.** When waiting is cheap, always asking for confirmation does slightly better (980 vs 975). The paper has to explain when learning is worth it.

![Correct completions by rule](results/relay_cross_execution.png)

*Relay 015, Qwen3-4B. Diamonds are fixed rules. Circles are the unchanged agent and the learned policies. The axis does not start at zero.*

## Studies

Main holds only the core idea. Each study has its own branch and draft pull request, with its tables, figures, scripts and source files.

| # | Question | Status | Answer so far |
|---|---|---|---|
| 001 | [Can a second execution correct false successes?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/001-second-execution/studies/001-second-execution) | Done, copied from Relay | Yes in one simulator, replicated on fresh requests. Not on public tasks. |
| 002 | [Which feedback signal should the agent learn from?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/002-feedback-signal/studies/002-feedback-signal) | Done, copied from Relay | Verified delivery teaches better than "ticket closed". |
| 003 | [Does the agent trust a grader more than a student?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/003-hint-wording/studies/003-hint-wording) | Done, copied from Relay | No clear sign. The gap came from the wording, not the sender. |
| 004 | [Does trying again help without good feedback?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/004-retry-feedback/studies/004-retry-feedback) | Done, checked here | Only a little. The big gain needs feedback that names the true cause. |
| 005 | [Does a second run alone expose a wrong diagnosis?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/005-second-run-check/studies/005-second-run-check) | Done, checked here | Only partly. Two runs often repeat the same mistake. |
| 006 | [Can an automatic judge or learned rules be trusted?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/006-judge-and-rules/studies/006-judge-and-rules) | Done, copied | The keyword judge is easy to fool. Learned safety rules help but still let some unsafe actions through. |
| 007 | [Can the SRE simulator test our main claim?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/007-sre-simulator/studies/007-sre-simulator) | Blocked | Not yet. It cannot produce a false success. |
| 008 | [What do REx and AutoHarness report?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/008-published-baselines/studies/008-published-baselines) | Done, copied from papers | Both improve an agent without changing weights, and both rely on feedback they can trust. |
| 009 | [Does the idea carry over to coding?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/009-livecodebench-pilot/studies/009-livecodebench-pilot) | Planned, no results yet | Go or stop around Jan 5. |
| 010 | [When is learning better than always confirming?](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/010-always-confirm/studies/010-always-confirm) | Planned, owner open | The main threat to the paper. No results yet. |

[All pull requests](https://github.com/bei-bei-wang/cross-execution-evidence/pulls) · [Open questions](https://github.com/bei-bei-wang/cross-execution-evidence/issues)

## Read in this order

1. [docs/evidence.md](docs/evidence.md): each claim, its numbers and its limits
2. [docs/plan.md](docs/plan.md): dates, open experiments and decisions
3. [docs/how_we_work.md](docs/how_we_work.md): what goes in main, a branch or an issue

Look these up when you need them: [related work](docs/related_work.md), [128 references](docs/references.md) with [BibTeX](docs/references.bib), [Relay sources](docs/relay_sources.md), [key numbers as CSV](results/key_results.csv).
