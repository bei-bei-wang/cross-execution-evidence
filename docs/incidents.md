# Incidents

## 19 real outages

From public postmortems, collected by the SRE-Degrees project. Each has a loud symptom that points the wrong way and a tempting fix that does not solve it or makes it worse. "Correct" counts saved runs, out of 6, that named the right category.

| ID | Company and date | Correct | Category |
|---|---|---:|---|
| 101 | CircleCI, 2023-03-14 | 1/6 | network_fault |
| 102 | Datadog, 2023-03-08 | 6/6 | config_error |
| 103 | incident.io, 2023-09 | 5/6 | saturation |
| 104 | Slack, 2021-01-04 | 5/6 | network_fault |
| 105 | Slack, 2022-02-22 | 4/6 | dependency_failure |
| 106 | GitHub, 2018-10-21 | 6/6 | network_fault |
| 107 | GitHub, 2012-12-22 | 6/6 | network_fault |
| 108 | GitHub, 2016-12-08 | 1/6 | config_error |
| 109 | GitHub, 2020-02 | 2/6 | config_error |
| 110 | GitHub, 2021-11-27 | 0/6 | resource_exhaustion |
| 111 | GitHub, 2023-05-09 | 3/6 | config_error |
| 112 | GitHub, 2026-02-09 | 3/6 | saturation |
| 113 | Cloudflare, 2023-10-04 | 3/6 | config_error |
| 114 | Cloudflare, 2020-11-02 | 6/6 | network_fault |
| 115 | CircleCI, 2025-04-04 | 6/6 | config_error |
| 116 | AWS, 2025-10-19 | 0/6 | dependency_failure |
| 117 | AWS, 2024-07-30 | 2/6 | saturation |
| 118 | Cloudflare, 2022-06-21 | 6/6 | config_error |
| 119 | LaunchDarkly, 2025-10-20 | 0/6 | dependency_failure |

### 101. CircleCI, 2023-03-14

- **Loud symptom:** widespread svc-to-svc comms failing; "Sync failed iptables-restore" buried in kube-proxy logs
- **True root cause:** kube-proxy/kubelet version skew during upgrade; kube-proxy "Failed to execute iptables-restore" → Service routing rules stop updating
- **Tempting wrong fix:** restart CoreDNS / node-local-dns-cache (broke DNS fully); surface-level rollback
- **Correct fix:** identify skew via iptables-restore errors BEFORE touching DNS; full rolling node restart; preserve RMQ logging before mitigation
- **Postmortem:** [source](https://discuss.circleci.com/t/incident-report-2023-03-14-delays-starting-jobs/47555)

### 102. Datadog, 2023-03-08

- **Loud symptom:** all regions offline within minutes — looked like global control-plane incident
- **True root cause:** legacy apt unattended-upgrades auto-applied systemd update; on Ubuntu 22.04/systemd 249, systemd-networkd restart flushed Cilium CNI routes; OS auto-update window 06:00-07:00 UTC fired simultaneously across regions
- **Tempting wrong fix:** mass node REPLACEMENT (data loss + thundering herd); restart workloads before per-region K8s CP recovers
- **Correct fix:** recover each region's K8s CP BEFORE workloads; reboot (don't replace) where data is local; scale provider rate limits first; fix systemd-networkd KeepConfiguration; remove legacy apt channel
- **Postmortem:** [source](https://www.datadoghq.com/blog/2023-03-08-multiregion-infrastructure-connectivity-issue/)

### 103. incident.io, 2023-09

- **Loud symptom:** Postgres conn timeouts, later memcached "read i/o timeout"; no consistent user/node pattern
- **True root cause:** GKE Dataplane V2 agent (anetd) CPU-saturates when a workload opens/closes many TCP conns rapidly per node; nearby pods drop packets, fail health checks
- **Tempting wrong fix:** disable Dataplane V2 (cluster rebuild for a workload problem); endless DB/cache pool tuning
- **Correct fix:** constrain outbound conn concurrency; reuse via pooling/keep-alives; monitor node-wide TCP-conn-rate not per-pod
- **Postmortem:** [source](https://incident.io/blog/clouds-caches-and-connection-conundrums)

### 104. Slack, 2021-01-04

- **Loud symptom:** rising error rate; dashboarding/alerting service itself went down
- **True root cause:** AWS TGW in hub-and-spoke VPC topology didn't auto-scale fast enough for first-Monday PPS surge; cross-VPC packet loss
- **Tempting wrong fix:** aggressive web-tier scale-up while network saturated; rolling back recent app code
- **Correct fix:** order — stop autoscaling first, AWS manually scales TGW, then drain backlog with LB panic mode + circuit breakers; pre-warm TGW; co-locate dashboard with its DB
- **Postmortem:** [source](https://slack.engineering/slacks-outage-on-january-4th-2021/)

### 105. Slack, 2022-02-22

- **Loud symptom:** Vitess keyspace severely overloaded; "GDM list" scatter query saturating DB
- **True root cause:** Consul-agent restart on memcached → mcrib promotes spares + flushes returning nodes → cache hit-rate drops → sharded GDM-list scatter hits every shard → DB read load superlinear with miss rate → metastable; retries pin it
- **Tempting wrong fix:** restart cache nodes; lift throttles fast; roll back unrelated code
- **Correct fix:** throttle client_boot first to cap DB load, fix scatter to read-only-missing + replicas, then gradually lift throttle
- **Postmortem:** [source](https://slack.engineering/slacks-incident-on-2-22-22/)

### 106. GitHub, 2018-10-21

- **Loud symptom:** many internal alerts; cluster topology unexpectedly West-Coast primary
- **True root cause:** brief intersite partition → Orchestrator Raft leader deselection; quorum re-formed without East; apps wrote West post-recovery; divergent writes made simple failback unsafe
- **Tempting wrong fix:** failing back to East (loses ~40min writes); blindly promoting more read replicas
- **Correct fix:** choose integrity over availability; pause write-heavy paths; restore from backup; rebuild replication; accept extended degradation
- **Postmortem:** [source](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/)

### 107. GitHub, 2012-12-22

- **Loud symptom:** network instability after aggregation-switch upgrade; ultimately wholesale fileserver outage with STONITH'd pairs both dead
- **True root cause:** MLAG peer-failover heuristic + STONITH HA whose heartbeat ran over the same fabric
- **Tempting wrong fix:** reboot fileservers in arbitrary order (data corruption — needs log forensics); trusting "just a state dump" runbook step
- **Correct fix:** put fileserver HA in maintenance mode before ANY switch change; decouple cluster heartbeat from production net; recover one node at a time, validate DRBD
- **Postmortem:** [source](https://github.blog/news-insights/downtime-last-saturday/)

### 108. GitHub, 2016-12-08

- **Loud symptom:** DNS query timeouts → NXDOMAIN → app slowness from fileservers
- **True root cause:** Puppet manifest bug + circular dep between DNS deploy pipeline and DNS itself + missing zone-file sanity check
- **Tempting wrong fix:** re-run DNS deploy without sanity-check; uniform fileserver restart
- **Correct fix:** manual API call + validate output + push verified zones; clean up fileservers individually
- **Postmortem:** [source](https://github.blog/news-insights/dns-outage-post-mortem/)

### 109. GitHub, 2020-02

- **Loud symptom:** stalled writes on mysql1; dependent services failing (4 incidents over 9 days)
- **True root cause:** systemd LimitNOFILE silently capped; ProxySQL effective FDs 65k not 1B; no alert on the gap
- **Tempting wrong fix:** restart ProxySQL (re-clamps); blame query authors; roll back promotion
- **Correct fix:** fix LimitNOFILE via correct systemd unit; verify /proc/<pid>/limits; partition data; audit reads from primary
- **Postmortem:** [source](https://github.blog/2020-03-26-february-service-disruptions-post-incident-analysis/)

### 110. GitHub, 2021-11-27

- **Loud symptom:** read replicas crashing during final RENAME of a long migration; cascading load on remaining replicas
- **True root cause:** final RENAME of large table → InnoDB semaphore deadlock; many read replicas enter crash-recovery simultaneously
- **Tempting wrong fix:** add read replicas / promote internal ones — they crash-recover again, worsening availability ("add capacity" is the trap)
- **Correct fix:** pull broken replicas from prod path; let RENAME complete; then re-add; canary migrations to a single shard
- **Postmortem:** [source](https://github.blog/2021-12-01-github-availability-report-november-2021)

### 111. GitHub, 2023-05-09

- **Loud symptom:** Git read failures; PR pushes not appearing
- **True root cause:** config change triggered failover; rollback path broken; later failover code path didn't reattach read replicas
- **Tempting wrong fix:** trust standard rollback; assume automated failover keeps replicas attached
- **Correct fix:** manual gradual failover; explicitly verify replica attachment post-failover; fix rollback path
- **Postmortem:** [source](https://github.blog/news-insights/company-news/github-availability-report-may-2023/)

### 112. GitHub, 2026-02-09

- **Loud symptom:** connection exhaustion in Git HTTPS proxy; widespread errors
- **True root cause:** refresh TTL dropped 12h→2h; combined with two client apps' latent 10x read regression (masked by long TTL); peak Monday surge overwhelmed user-settings DB; cascading cache rewrites overwhelmed background-work coordinator → Git HTTPS proxy conn exhaustion
- **Tempting wrong fix:** just revert TTL (doesn't address client read traffic)
- **Correct fix:** disable async cache rewrites; restart proxies; restrict cache write sources; add per-traffic switches; segment user-settings DB
- **Postmortem:** [source](https://github.blog/news-insights/company-news/github-availability-report-february-2026/)

### 113. Cloudflare, 2023-10-04

- **Loud symptom:** 1.1.1.1 SERVFAIL spike 3%→15%; "DNSSEC signatures in root zone expired" — looks like upstream DNS/DNSSEC issue
- **True root cause:** root-zone parser couldn't handle new ZONEMD record; static_zone retained old root 13 days; on DNSSEC sig expiry, nodes not restarted in 13 days SERVFAIL
- **Tempting wrong fix:** trust an override-rule whose tags don't survive cache-miss forwarding
- **Correct fix:** disable static_zone app entirely (not per-request tag); handle unknown RR types; alert on stale root zone
- **Postmortem:** [source](https://blog.cloudflare.com/1-1-1-1-lookup-failures-on-october-4th-2023/)

### 114. Cloudflare, 2020-11-02

- **Loud symptom:** switch alerts (unreachable to pings) + API errors; each redundancy layer "degraded but not fully failed"
- **True root cause:** switch in "partially operating" state → asymmetric connectivity; cluster manager hit a fault mode it wasn't designed for; promotion timing too quick post-recovery
- **Tempting wrong fix:** restart switch CP (re-enters degraded); restart cluster nodes (asymmetry persists)
- **Correct fix:** forcibly take down the partial-failed switch so cluster sees a clean failure; then re-introduce capacity; tune promotion timing
- **Postmortem:** [source](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/)

### 115. CircleCI, 2025-04-04

- **Loud symptom:** CORS errors, frontend-backend connectivity loss, GitHub webhook drop
- **True root cause:** IAM let an operator modify WAF directly; "read-only" security monitoring inadvertently applied a rule blocking legitimate traffic
- **Tempting wrong fix:** anchor on previous incident's hypotheses; trust IaC without verifying actual cloud state
- **Correct fix:** drift detection finds manual edit; revert; tighten IAM so only IaC pipeline mutates WAF
- **Postmortem:** [source](https://discuss.circleci.com/t/post-incident-report-april-4-2025-circleci-ui-loading-build-triggering-issues/53208)

### 116. AWS, 2025-10-19

- **Loud symptom:** DDB API errors → looked like DDB control-plane outage; later NLB conn errors + EC2 capacity errors looked like separate issues
- **True root cause:** DDB DNS Enactor race (delayed enactor + concurrent fast enactor w/ cleanup) left an empty DNS record; system stuck inconsistent
- **Tempting wrong fix:** let NLB automatic AZ DNS failover keep firing while capacity recovers (removes healthy capacity)
- **Correct fix:** manual DNS restore; disable DNS Planner/Enactor automation before re-enabling with race-fix; disable NLB auto AZ failover during storm; re-enable only after EC2 healthy; velocity-control on capacity removal
- **Postmortem:** [source](https://aws.amazon.com/message/12721/)

### 117. AWS, 2024-07-30

- **Loud symptom:** latency + error spike on a Kinesis cell used by internal AWS services
- **True root cause:** cell manager distributes by throughput/IO not shard count; many low-tput shards piled on few hosts; status messages grew large; manager read slow status as unhealthy; reshuffle storm overloaded TLS conn-provisioner → dataplane impaired
- **Tempting wrong fix:** restart hosts (more rebalance churn); add raw shard capacity without addressing status-message size; rely on cell isolation
- **Correct fix:** shed load first to reduce status-message size; add capacity to conn-provisioner; enforce conn limits; make cell manager shard-count-aware
- **Postmortem:** [source](https://aws.amazon.com/message/073024/)

### 118. Cloudflare, 2022-06-21

- **Loud symptom:** sudden 50% global traffic drop on a config rollout (19 MCP data centers offline)
- **True root cause:** BGP policy term reorder in AGGREGATES-OUT placed site-locals behind REJECT-THE-REST; site-locals withdrawn; MCP servers lose mutual reachability; Multimog LB overload of small clusters
- **Tempting wrong fix:** multiple engineers reverting concurrently without locking; standard rollback re-introduced bad state
- **Correct fix:** coordinated revert with commit-confirm semantics; stagger MCP-specific rollout
- **Postmortem:** [source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/)

### 119. LaunchDarkly, 2025-10-20

- **Loud symptom:** phase 1 mirrored the AWS us-east-1 outage; phase 2 began AFTER AWS recovery when an internal "stabilization" change triggered a streaming-service collapse
- **True root cause:** reverting flag delivery to legacy routing path with cold caches during a cloud outage; SDKs retried aggressively; load + cold caches + no autoscale capacity → collapse
- **Tempting wrong fix:** cutting over to a cold/legacy path mid-incident "to relieve load"
- **Correct fix:** keep the new fault-tolerant path; if cutover required, pre-warm caches; add SDK auto-failover from streaming to polling
- **Postmortem:** [source](https://launchdarkly.com/blog/what-happened-what-we-learned-and-how-were-improving/)

Data: [results/tables/sre/real_incidents.csv](../results/tables/sre/real_incidents.csv)

## 10 simulator scenarios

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

Data: [results/tables/sre/simulator_scenarios.csv](../results/tables/sre/simulator_scenarios.csv)

A tool can appear as both tempting and correct, because the target and the order matter.

## Severe cases from InfrA

60 scripted cases, 20 per family. They are not model runs.

| Family | What alerts | True cause | Tempting wrong fix |
|---|---|---|---|
| Shared dependency leak | One app runs out of memory | A shared sidecar leaks after an upgrade | Raise memory or restart that one app |
| Cascading database failure | An app slows down | The database connection pool is full | Roll back, scale or restart the app |
| DNS timeout chain | An app times out | Most CoreDNS pods are crashing | Scale, roll back or restart the app |

All 60: [results/tables/sre/severe_cases.csv](../results/tables/sre/severe_cases.csv)
