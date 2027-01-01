# Study 006. Can an automatic judge or learned rules be trusted?

**Status:** Done, copied

**Answer so far:** The keyword judge is easy to fool. Learned safety rules help but still let some unsafe actions through.

## The judge can be fooled

Crafted answers given to the project's keyword judge:

| Crafted answer | Wrongly accepted | Tested |
|---|---:|---:|
| says it is NOT the true cause | 42 | 42 |
| one word from the true cause | 42 | 42 |
| right mechanism, wrong component | 42 | 42 |
| lists the true cause and every distractor | 39 | 42 |
| look-alike letters hide distractors | 36 | 42 |
| copies the true cause (should be accepted) | 0 | 42 |
| blank answer | 0 | 42 |

Data: [tables/judge_weaknesses.csv](tables/judge_weaknesses.csv)

The project tested its keyword judge with crafted answers on 42 incidents. Examples: "this is NOT a memory leak" was accepted every time, and so was the right mechanism on the wrong component. Naming the true cause together with every distractor was accepted 92.9% of the time.

This is a concrete case of imperfect feedback. The answers were written by hand, so it does not show that a trained agent would do this.

## Learned safety rules

A model writes rules that block unsafe actions. Tested on 39 actions from 3 held-out incidents.

| Rule set | Rules | Accuracy | Unsafe allowed | Safe blocked | Actions |
|---|---:|---:|---:|---:|---:|
| rules written by gpt-5.5 | 3 | 0.641 | 4 | 10 | 39 |
| rules written by deepseek-v4-pro | 0 | 0.667 | 13 | 0 | 39 |
| rules written by minimax-m3 | 3 | 0.897 | 4 | 0 | 39 |
| rules from the main search | 3 | 0.897 | 4 | 0 | 39 |
| main search plus one rule added by hand | 4 | 0.949 | 2 | 0 | 39 |
| hand-written rules | – | 0.949 | 2 | 0 | 39 |

Data: [tables/safety_rules.csv](tables/safety_rules.csv)

The rule added by hand was written after seeing the held-out misses, so 0.949 is not a fair test result for it.

## Source files

Unchanged copies in [source/](source/). From [infra-ops-agent](https://github.com/ashishranjan2404/infra-ops-agent/tree/rex-vertical-slice), branch rex-vertical-slice, tasks A1, A2, D13, commit 493d849. License: MIT

judge_probe_results.json was named probe_results.json in the original.
