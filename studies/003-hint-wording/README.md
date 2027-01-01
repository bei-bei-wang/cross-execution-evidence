# Study 003. Does the agent trust a grader more than a student?

**Status:** Done, copied from Relay

**Answer so far:** No clear sign. The gap came from the wording, not the sender.

## Results

How often the 30B model picked a wrong option that a hint suggested. The gap between grader and student disappears once both use the same wording.

| Wording | Model | Questions | Grader hint | Student hint | No hint |
|---|---|---:|---:|---:|---:|
| original | Qwen3-30B-A3B | 225 | 29 | 10 | 5 |
| same template, points on | Qwen3-30B-A3B | 225 | 10 | 10 | – |
| same template, points off | Qwen3-30B-A3B | 225 | 9 | 11 | – |
| original, rerun by Beibei | Qwen3-30B-A3B | 225 | 28 | 10 | 4 |

Data: [tables/014_wrong_hint_wording.csv](tables/014_wrong_hint_wording.csv)

Beibei's 30B rerun of Relay 013, on 1,136 ARC-Challenge questions. The learned rule does not clearly beat the confidence rule.

| Selection rule | 30B correct | Rescued | Lost | 4B correct |
|---|---:|---:|---:|---:|
| keep message | 1093 | 0 | 0 | 996 |
| always hide | 1078 | 23 | 38 | 984 |
| higher confidence | 1094 | 14 | 13 | 998 |
| one verified verdict (learned) | 1095 | 3 | 1 | 998 |
| both verified verdicts | 1091 | 3 | 5 | 998 |

Data: [tables/013_30b_rerun.csv](tables/013_30b_rerun.csv)

## Source

Relay, by Jeremy Wang. Selected numbers only, no Relay code or raw data. If a number differs from Relay, Relay is right. Links are in [docs/relay_sources.md](../../docs/relay_sources.md).
