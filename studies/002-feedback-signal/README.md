# Study 002. Which feedback signal should the agent learn from?

**Status:** Done, copied from Relay

**Answer so far:** Verified delivery teaches better than "ticket closed".

## Results

**Which signal (Relay 017).** Verified delivery beats ticket closure. Penalizing blocked actions removes blocks but adds no deliveries.

| Training signal | Model | Correct | Wrong closures | Blocked tasks | Total |
|---|---|---:|---:|---:|---:|
| ticket closure | Qwen3-4B | 792 | 121 | 25 | 1024 |
| ticket closure | Qwen3-30B-A3B | 842 | 133 | 21 | 1024 |
| ticket closure minus blocked | Qwen3-4B | 792 | 121 | 0 | 1024 |
| ticket closure minus blocked | Qwen3-30B-A3B | 842 | 133 | 0 | 1024 |
| verified delivery | Qwen3-4B | 856 | 52 | 42 | 1024 |
| verified delivery | Qwen3-30B-A3B | 924 | 41 | 25 | 1024 |
| verified delivery minus blocked | Qwen3-4B | 847 | 62 | 0 | 1024 |
| verified delivery minus blocked | Qwen3-30B-A3B | 924 | 43 | 0 | 1024 |
| verified delivery minus shuffled blocked | Qwen3-4B | 843 | 69 | 25 | 1024 |
| verified delivery minus shuffled blocked | Qwen3-30B-A3B | 917 | 53 | 21 | 1024 |

Data: [tables/017_training_signals.csv](tables/017_training_signals.csv)

**Against fixed rules (Relay 017)**

| Policy | Model | Correct | Wrong closures | Blocked tasks | Total |
|---|---|---:|---:|---:|---:|
| send now | Qwen3-4B | 765 | 108 | 169 | 1024 |
| send now | Qwen3-30B-A3B | 796 | 121 | 170 | 1024 |
| always renew | Qwen3-4B | 397 | 97 | 0 | 1024 |
| always renew | Qwen3-30B-A3B | 401 | 120 | 0 | 1024 |
| always confirm | Qwen3-4B | 406 | 9 | 140 | 1024 |
| always confirm | Qwen3-30B-A3B | 398 | 1 | 141 | 1024 |
| renew if receipt is stale | Qwen3-4B | 792 | 121 | 0 | 1024 |
| renew if receipt is stale | Qwen3-30B-A3B | 842 | 133 | 0 | 1024 |
| deadline and confirmation rule | Qwen3-4B | 769 | 94 | 120 | 1024 |
| deadline and confirmation rule | Qwen3-30B-A3B | 794 | 105 | 121 | 1024 |
| learned: verified delivery | Qwen3-4B | 856 | 52 | 42 | 1024 |
| learned: verified delivery | Qwen3-30B-A3B | 924 | 41 | 25 | 1024 |
| learned: fewest blocks with quality limit | Qwen3-4B | 847 | 62 | 0 | 1024 |
| learned: fewest blocks with quality limit | Qwen3-30B-A3B | 924 | 43 | 0 | 1024 |

Data: [tables/017_policies.csv](tables/017_policies.csv)

## Fewer blocks is not better work

**Status: supported in simulation (Relay 017).**

Adding a penalty for blocked actions to ticket closure changed 44 decisions (4B) and 40 (30B). No delivery outcome changed. With verified delivery as the target, the same penalty raised wrong closures from 52 to 62 (4B) and from 41 to 43 (30B).

## Source

Relay, by Jeremy Wang. Selected numbers only, no Relay code or raw data. If a number differs from Relay, Relay is right. Links are in [docs/relay_sources.md](../../docs/relay_sources.md).
