# Cross-execution evidence for imperfect feedback

Working repo for an ICML 2027 submission. Private. Draft, nothing here is final.

**Question.** An agent is told "success" by a weak signal, such as a closed ticket or a passing sample test. Some of those successes are false. Can a second execution of the same request show which ones are false, and does removing them make the agent's next decisions better?

**中文一句话：** 同一个请求再执行一次，能不能找出“假成功”，让 agent 学得更好？

## Where things stand (Dec 31, 2026)

- **Supported in one simulator, and replicated on fresh requests from the same generator.** Correcting labels with a second execution raised correct completions from 898 to 919 of 1,024.
- **Not shown on public tasks.** On τ²-Bench the corrected and uncorrected policies tied.
- **Main threat.** When waiting is cheap, always asking for confirmation does slightly better (980 vs 975). The paper has to explain when learning is worth it.

## Read in this order

**Start with [results/](results/README.md): every useful result as tables and figures.**

1. [docs/evidence.md](docs/evidence.md): each claim, its numbers and its limits
2. [docs/plan.md](docs/plan.md): dates, open experiments and decisions
3. [docs/sources.md](docs/sources.md): which Relay studies we use, and which we leave out
4. [docs/sre.md](docs/sre.md): what the SRE hackathon project adds, and what is broken
5. [docs/related_work.md](docs/related_work.md): REx and AutoHarness
6. [data/key_results.csv](data/key_results.csv): the Relay numbers in one table
7. [external/](external/README.md): copied files, with sources and licenses

## Credit

The Relay experiments were designed and run by Jeremy Wang ([JeremyJC67/Relay](https://github.com/JeremyJC67/Relay), private). This repo summarizes selected results and links to the originals. It contains no Relay code or raw data. The SRE material comes from the repos listed in [external/](external/README.md). If a number here differs from Relay, Relay is right.

Please do not share Relay results outside this repo without Jeremy's agreement.
