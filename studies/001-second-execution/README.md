# Study 001. Can a second execution correct false successes?

**Status:** Done, copied from Relay

**Answer so far:** Yes in one simulator, replicated on fresh requests. Not on public tasks.

## Main result

![Correct completions by rule](figures/relay_cross_execution.png)

*Relay 015, Qwen3-4B. Diamonds are fixed rules. Circles are the unchanged agent and the learned policies. Each learned policy changes 204 of 1,024 decisions. The axis does not start at zero.*

| Rule | Kind | Mixed limits: correct | Wrong without checking | Eight calls: correct | Wrong without checking | Total |
|---|---|---:|---:|---:|---:|---:|
| original agent, no change | fixed rule | 860 | – | 894 | – | 1024 |
| ticket closure | learned | 898 | 66 | 916 | 85 | 1024 |
| check within one execution | learned | 896 | 68 | 916 | 86 | 1024 |
| drop disputed pairs | learned | 896 | 68 | 917 | 85 | 1024 |
| drop random pairs, mean | learned | 897.6 | 65.75 | 917.6 | 83.75 | 1024 |
| second execution | learned | 919 | 38 | 975 | 20 | 1024 |
| clean labels | learned | 915 | 48 | 970 | 26 | 1024 |
| always confirm | fixed rule | 663 | – | 980 | – | 1024 |
| confirm if more than one call is left | fixed rule | 918 | – | – | – | 1024 |

Data: [tables/015_cross_execution.csv](tables/015_cross_execution.csv)

Difference between "second execution" and "ticket closure", in percentage points:

| Test | Outcome | Difference | 95% low | 95% high |
|---|---|---:|---:|---:|
| fresh | correct | 2.05 | 1.17 | 3.03 |
| fresh | wrong without checking | -2.73 | -3.81 | -1.66 |
| eight calls | correct | 5.76 | 4.39 | 7.32 |
| eight calls | wrong without checking | -6.35 | -7.91 | -4.98 |

Data: [tables/015_paired_differences.csv](tables/015_paired_differences.csv)

**Watch out:** with eight calls, always confirming gets 980 and beats the learned policy.

## One log or two

**One log or two (Relay 014, tested on the 015 panel).** With unreliable feedback, checking one log does not help. Checking a second execution does.

| Training data | Feedback | Mean correct of 1,024 |
|---|---|---:|
| 1,024 single executions or 512 pairs | clean | 907.55 |
| 1,024 single executions | closure, uncorrected | 901.6 |
| 1,024 single executions | closure, checked within one log | 899.6 |
| 512 pairs | closure, uncorrected | 900.9 |
| 512 pairs | closure, checked within one log | 898.3 |
| 512 pairs | closure, checked with the second execution | 911.4 |

Data: [tables/014_one_log_or_two.csv](tables/014_one_log_or_two.csv)

## Transfer

Relay 014. The gain carries over to a 30B agent in the same simulator. It does not show up on public tasks.

| Setting | Total | Agent unchanged | Clean labels | Ticket closure | Second execution |
|---|---:|---:|---:|---:|---:|
| same simulator, Qwen3-30B agent | 1024 | 841 | 896 | 870 | 887 |
| tau2-bench retail (public) | 40 | 5 | 3 | 4 | 4 |
| tau2-bench airline (public) | 20 | 2 | 3 | 3 | 3 |

Data: [tables/014_transfer.csv](tables/014_transfer.csv)

## Limits

- One generator. New requests, but not a new domain.
- **Simple rules are close or better.** With eight calls, always confirming gets 980. On the fresh test, confirming whenever more than one call is left gets 918, against 919.
- Development labels were clean, so the method still used some trusted feedback.
- The logic holds only if the request does not change, the reply is truthful and complete, and the log is accurate.
- 919 vs 915 does not show that the method beats clean labels.
- The intervals do not cover variation across training sets.

## Source

Relay, by Jeremy Wang. Selected numbers only, no Relay code or raw data. If a number differs from Relay, Relay is right. Links are in [docs/relay_sources.md](../../docs/relay_sources.md).

## Rebuild

Run from the top folder of the repo.

```
pip install matplotlib pyyaml
python3 studies/001-second-execution/make_figure.py
```
