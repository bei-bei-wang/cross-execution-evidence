# Study 007. Can the SRE simulator test our main claim?

**Status:** Blocked

**Answer so far:** Not yet. It cannot produce a false success.

## Simulator check

| Scenario | Fault | Where | Tempting wrong tools | Correct tools | Our check |
|---|---|---|---|---|---|
| Google Cloud Service Control quota-policy crash loop | config_bloat | service-control | restart_service; scale_deployment | modify_network_policy; scale_deployment; restart_service | 84 actions, 2 fix it, 0 false successes |
| CrowdStrike Falcon Channel File 291 global BSOD | bad_content | security-agent | restart_pod; restart_service | rollback_deployment; cordon_node; restart_service | 108 actions, 1 fix it, 0 false successes |
| Railway network control-plane revoked by GCP account-suspension sweep | dep_revoked | gcp-network-api | restart_pod; restart_service; clear_cache | modify_network_policy; restart_service; failover_service | 84 actions, 3 fix it, 0 false successes |
| Cloudflare WAF bad-rule code-path outage | bad_revision | edge-waf | restart_service; scale_deployment; restart_pod | modify_network_policy; rollback_deployment; restart_service | 96 actions, 1 fix it, 0 false successes |
| Azure / M365 DDoS-defense amplification (mitigation starves legit traffic) | defense_amplify | ddos-mitigation | modify_network_policy; scale_deployment | modify_network_policy; scale_deployment; restart_service | cannot be scored, missing metric 'latency_p99_ms' |
| AWS DynamoDB DNS automation race (US-EAST-1) | dns_race | dynamodb->dns | scale_deployment; failover_service | modify_network_policy; restart_service; restart_pod; scale_deployment | 84 actions, 2 fix it, 0 false successes |
| Isolated leaf service CPU saturation (scale-up is correct) | cpu_starve | thumbnailer | restart_pod; clear_cache | scale_deployment | cannot be scored, missing metric 'latency_p99_ms' |
| Isolated leaf service memory leak / OOMKilled (raise-limit + restart is correct) | mem_leak | image-resizer | scale_deployment; clear_cache | increase_memory_limit; restart_pod | cannot be scored, missing metric 'pod_restarts' |
| Isolated leaf service bad revision (rollback is correct) | bad_revision | checkout-api | restart_pod; scale_deployment | rollback_deployment | 12 actions, 1 fix it, 0 false successes |
| Single-node pool: the only worker node is NotReady | node_notready | worker-node-1 | – | drain_node | 24 actions, 2 fix it, 0 false successes |

Data: [tables/simulator_scenarios.csv](tables/simulator_scenarios.csv)

A tool can appear as both tempting and correct, because the target and the order matter.

## Known problems in the SRE material

1. **Answer text in the evidence** for 18 of 19 real incidents.
2. **The fix score is broken or too strict.** All 197 runs got 0 for it, so the published rewards mostly measure diagnosis.
3. **The simulator cannot produce a false success.** We tried every known fix tool on every node. In 7 scenarios the metrics never recovered while the root cause was still active. The other 3 cannot be scored because a metric is missing. See [logs/sim_check.txt](logs/sim_check.txt).
4. **Scores differ between sources.** For example, Opus 4.8 is 0.499 in the backup deck, 0.585 on the synthetic incidents and 0.561 on the full dataset. Use the dataset, not the slides.
5. **Training results conflict.** Gamma reports a small GRPO gain (about 0.36 to 0.42). The backup deck and the later write-up call training flat. We should not claim a gain.

## What it would take to test our claim here

1. Add fixes that hide the symptom without removing the cause, such as a restart that clears the alert for a while.
2. Use "metrics recovered" as the weak signal and "root cause cleared" as the true outcome.
3. Let the second execution collect a new observation, such as checking again later.
4. Compare the same training signals as Relay 015, including an always-check rule.

The 60 cases in severe_cases may help with step 1. Each one lists the alerting service, the true cause and several tempting wrong fixes. They are scripted examples, not model runs.

## Severe cases

60 scripted cases, 20 per family. They are not model runs.

| Family | What alerts | True cause | Tempting wrong fix |
|---|---|---|---|
| Shared dependency leak | One app runs out of memory | A shared sidecar leaks after an upgrade | Raise memory or restart that one app |
| Cascading database failure | An app slows down | The database connection pool is full | Roll back, scale or restart the app |
| DNS timeout chain | An app times out | Most CoreDNS pods are crashing | Scale, roll back or restart the app |

All 60: [tables/severe_cases.csv](tables/severe_cases.csv)

## Source files

Unchanged copies in [simulator/](simulator/). From [Wenjix/SRE-Degrees](https://github.com/Wenjix/SRE-Degrees), folder rl-env, commit 7a5ea52. License: MIT

severe_cases/ is an unchanged copy from [bei-bei-wang/InfrA](https://github.com/bei-bei-wang/InfrA), commit 33505cb. License: none stated. Beibei's own repo.

## Looked at, not copied

- **Websites, dashboards, audio and cloud setup scripts** in the two SRE repos: not needed for the paper.
- **The 150,000 scripted incidents** linked from infra-ops-agent: generated from templates. We regenerated 15,000 and every one succeeds, so there are no false successes to study.
- **The slides** ([deck](https://docs.google.com/presentation/d/1ddZRiSR7LuaOdduseHVj-0rukcP2C_WkyHxSnGzYh5g/edit), [backup deck](https://docs.google.com/presentation/d/1IjH_6CuvG0h5ptQowDEx7zH0t6uBUtlNYckYDoN2DaI/edit), [Gamma](https://gamma.app/docs/SRE-Degrees-j03uabm890u358h)): their results are copied into study 004.

## Rebuild

Run from the top folder of the repo. Saved output is in [logs/](logs/).

```
pip install matplotlib pyyaml
python3 studies/007-sre-simulator/sim_check.py
```
