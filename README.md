# Cross-execution evidence for imperfect feedback

Working repo for an ICML 2027 submission. Private. Draft, nothing here is final.

**Question.** An agent is told "success" by a weak signal, such as a closed ticket or a passing sample test. Some of those successes are false. Can a second execution of the same request show which ones are false, and does removing them make the agent's next decisions better?

**中文一句话：** 同一个请求再执行一次，能不能找出“假成功”，让 agent 学得更好？

## Where things stand (Dec 31, 2026)

- **Supported in one simulator, and replicated on fresh requests from the same generator.** Correcting labels with a second execution raised correct completions from 898 to 919 of 1,024.
- **Not shown on public tasks.** On τ²-Bench the corrected and uncorrected policies tied.
- **Main threat.** When waiting is cheap, always asking for confirmation does slightly better (980 vs 975). The paper has to explain when learning is worth it.

![Correct completions by rule](results/relay_cross_execution.png)

*Relay 015, Qwen3-4B. Diamonds are fixed rules. Circles are the unchanged agent and the learned policies. The axis does not start at zero.*

## Studies

Main holds only the core idea. Each study has its own branch and draft pull request, with its tables, figures, scripts and source files.

**中文：** 主干只放核心想法。每个研究在自己的分支和 PR 里，点问题就能看到。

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

Look these up when you need them: [related work](docs/related_work.md), [citations](docs/references.bib), [Relay sources](docs/relay_sources.md), [key numbers as CSV](results/key_results.csv).

## Credit

The Relay experiments were designed and run by Jeremy Wang ([JeremyJC67/Relay](https://github.com/JeremyJC67/Relay), private). This repo summarizes selected results and links to the originals. It contains no Relay code or raw data. The SRE material comes from the repos listed in each study's README. If a number here differs from Relay, Relay is right.

Please do not share Relay results outside this repo without Jeremy's agreement.
