# Evidence

Numbers were copied from the Relay reports and checked against them on Dec 31, 2026. The experiments were not rerun for this repo.

## Claim 1. A second execution can correct false successes

**Status: supported in simulation, replicated (Relay 015).**

A service agent (frozen Qwen3-4B) either submits a delivery change or checks with the customer first. The ticket closes on any accepted write, so a wrong delivery can look like a success. During training only, the other execution of the same request is used to rule out false successes. Every learned policy below changes the same number of decisions (204).

| Training signal | Fresh test: correct | Wrong without checking | Eight-call test: correct | Wrong without checking |
|---|---:|---:|---:|---:|
| Ticket closure | 898 | 66 | 916 | 85 |
| Check within one execution | 896 | 68 | 916 | 86 |
| Drop disputed pairs | 896 | 68 | 917 | 85 |
| **Second execution** | **919** | **38** | **975** | **20** |
| Clean labels | 915 | 48 | 970 | 26 |

Out of 1,024 starts per test. Second execution minus ticket closure:

- Fresh test: correct +2.05 points (95% interval +1.17 to +3.03), wrong without checking −2.73 (−3.81 to −1.66)
- Eight-call test: correct +5.76 points (+4.39 to +7.32), wrong without checking −6.35 (−7.91 to −4.98)

**Limits**

- One generator. New requests, but not a new domain.
- **Simple rules are close or better.** With eight calls, always confirming gets 980. On the fresh test, confirming whenever more than one call is left gets 918, against 919.
- Development labels were clean, so the method still used some trusted feedback.
- The logic holds only if the request does not change, the reply is truthful and complete, and the log is accurate.
- 919 vs 915 does not show that the method beats clean labels.
- The intervals do not cover variation across training sets.

## Claim 2. Verified outcomes teach better than "ticket closed"

**Status: supported in simulation (Relay 017, exploratory comparison).**

| Training signal, same denial penalty | 4B correct | 30B correct |
|---|---:|---:|
| Ticket closure | 792 | 842 |
| Verified delivery | 847 | 924 |

Out of 1,024. This motivates the paper but is not surprising alone: the verified label is a stronger signal.

## Claim 3. Being blocked less often is not the same as doing better

**Status: supported in simulation (Relay 017).**

Adding a penalty for blocked actions to ticket closure changed 44 decisions (4B) and 40 (30B). No delivery outcome changed. With verified delivery as the target, the same penalty raised wrong closures from 52 to 62 (4B) and from 41 to 43 (30B).

## What is still missing

- **Public tasks.** τ²-Bench: closure and corrected tied at 4/40 retail and 3/20 airline. Only 4 of 60 tasks had different outcomes between the two executions, so there was little to learn from.
- **A new domain.** The LiveCodeBench pilot is the first attempt. See [plan.md](plan.md).
- **Cost.** A second execution is extra work. The comparison needs a matched budget.

## What we should not claim

- That the agent intends to cheat or seeks reward
- That model weights learned anything (they are frozen)
- That this works outside the simulator
