# Cross-execution evidence for imperfect feedback

Working repo for an ICML 2027 submission. Private. Draft, nothing here is final.

**Question.** An agent is told "success" by a weak signal, such as a closed ticket or a passing sample test. Some of those successes are false. Can a second execution of the same request show which ones are false, and does removing them make the agent's next decisions better?

**中文一句话：** 同一个请求再执行一次，能不能找出“假成功”，让 agent 学得更好？

## Where things stand (Dec 31, 2026)

- **Supported in one simulator, and replicated on fresh requests from the same generator.** Correcting labels with a second execution raised correct completions from 898 to 919 of 1,024.
- **Not shown on public tasks.** On τ²-Bench the corrected and uncorrected policies tied.
- **Main threat.** When waiting is cheap, always asking for confirmation does slightly better (980 vs 975). The paper has to explain when learning is worth it.

## Folders

```
docs/        what we claim, the plan, and background reading
results/     the numbers: one summary page, CSV tables and figures
analysis/    scripts that rebuild the SRE numbers and draw the figures
external/    files copied from other projects, unchanged
```

**中文：** `docs/` 看文字，`results/` 看数字，`analysis/` 是脚本，`external/` 是从别处复制来的原始文件。

## Read in this order

1. [results/README.md](results/README.md): every useful result as tables and figures. **Start here.**
2. [docs/evidence.md](docs/evidence.md): each claim, its numbers and its limits
3. [docs/plan.md](docs/plan.md): dates, open experiments and decisions

Look these up when you need them:

- [docs/relay_sources.md](docs/relay_sources.md): which Relay studies we use, and which we leave out
- [docs/sre_setting.md](docs/sre_setting.md): what the SRE hackathon project adds, and what is broken
- [docs/incidents.md](docs/incidents.md): the outages and test scenarios behind the SRE results
- [docs/related_work.md](docs/related_work.md): REx and AutoHarness, with citations in [docs/references.bib](docs/references.bib)
- [results/tables/relay/key_results.csv](results/tables/relay/key_results.csv): the main Relay numbers in one table
- [analysis/README.md](analysis/README.md): how to run each script
- [external/README.md](external/README.md): where the copied files come from, and their licenses

## Credit

The Relay experiments were designed and run by Jeremy Wang ([JeremyJC67/Relay](https://github.com/JeremyJC67/Relay), private). This repo summarizes selected results and links to the originals. It contains no Relay code or raw data. The SRE material comes from the repos listed in [external/](external/README.md). If a number here differs from Relay, Relay is right.

Please do not share Relay results outside this repo without Jeremy's agreement.
