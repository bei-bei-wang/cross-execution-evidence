# Sources in Relay

Links need access to the private Relay repo.

## Used

| Study | PR | What we take | Report |
|---|---|---|---|
| 014 | [#28](https://github.com/JeremyJC67/Relay/pull/28) | First exploratory result, τ²-Bench tie | [README](https://github.com/JeremyJC67/Relay/blob/experiments/relay-014-paired-learning/experiments/relay_014/README.md) |
| 015 | [#28](https://github.com/JeremyJC67/Relay/pull/28) | Replication, stress test, simple-rule controls | [README](https://github.com/JeremyJC67/Relay/blob/experiments/relay-014-paired-learning/experiments/relay_015/README.md) |
| 017 | [#29](https://github.com/JeremyJC67/Relay/pull/29) | Which signal teaches which decision | [channels.md](https://github.com/JeremyJC67/Relay/blob/experiments/relay-016-intervention-credit/experiments/relay_017/channels.md) |

## Useful discussion

- [#25](https://github.com/JeremyJC67/Relay/issues/25): design discussion, including Beibei's 30B rerun of 013. Its wrong-hint gap disappeared in 014 once both hints used the same wording.
- [#38](https://github.com/JeremyJC67/Relay/issues/38): Yimin's review. Missing evidence is not the same as a known failure.

## Left out on purpose

- **001–013:** early pilots, mostly on hold. Background only.
- **018–034:** a different question, whether a controller or harness should keep updating itself. Gains are small, mixed or exploratory so far.
