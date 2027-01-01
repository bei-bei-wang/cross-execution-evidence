# Plan

## Dates (Anywhere on Earth)

| Date | What |
|---|---|
| Dec 31 | Suggested date to create OpenReview accounts |
| About Jan 5 | LiveCodeBench pilot: go or stop |
| Jan 8 | Submission site opens |
| **Jan 14** | **Abstract due. No authors can be added or removed after this.** |
| **Jan 22** | **Full paper due (8 pages plus references and appendix)** |

Source: [ICML 2027 call for papers](https://icml.cc/Conferences/2027/CallForPapers). Title and abstract can still be edited until Jan 22, but a placeholder abstract that is later rewritten may be removed.

## Decisions needed before Jan 14

1. Is Claim 1 the single point of the paper?
2. Who are the authors, and who is the reciprocal reviewer?
3. If the pilot stops, do we submit a simulation-only paper or move to a later venue?

## Experiment 1. LiveCodeBench pilot (owner: Beibei)

Does the idea carry over to coding, where a visible sample test can pass on a wrong program?

- 30 easy and medium AtCoder problems, Qwen3-30B-A3B-Instruct-2507
- Path A submits the draft. Path B compares it with a slow, simple solution on small inputs, then fixes it.
- Hidden tests are used only for scoring, never as evidence.
- **Go** if there are at least 6 false successes, path B catches at least half, and at most 2 correct programs are wrongly accused. Otherwise stop.

Status: script ready, no model results yet.

## Experiment 2. When is learning worth it? (owner: open)

Compare the learned policy with "always confirm" and "confirm if calls remain", at several costs per check. This answers the main threat to Claim 1.

## Later, only if time allows

An SRE incident simulator as a second setting. It is not ready: it cannot yet produce a false success. See [study 007](https://github.com/bei-bei-wang/cross-execution-evidence/tree/experiments/007-sre-simulator/studies/007-sre-simulator) for the gaps and the steps needed.
