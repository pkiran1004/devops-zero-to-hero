# Interview preparation
Practice explaining a real example, trade-offs, evidence and recovery. Do not claim project exercises are employment experience.

| Question | Answer outline |
|---|---|
| Server slow? | Check load, CPU, memory, disk latency, network, recent changes; isolate bottleneck before action. |
| Disk full but du low? | Check deleted open files, mount boundaries and inodes with lsof and df -i. |
| DNS vs TLS failure? | Resolve host, check connectivity, inspect certificate chain and hostname, then HTTP. |
| Merge vs rebase? | Merge preserves branch topology; rebase rewrites commits. Avoid shared-history rewrites. |
| Image vs container? | Image is packaged filesystem/config; container is running isolated process. |
| CI vs CD? | CI integrates/tests; delivery keeps deployable; deployment automates release. |
| Terraform state lost? | Stop writes, recover protected backup, reconcile/import carefully and review plan. |
| Ansible idempotence? | Second run converges with no changes when desired state already exists. |
| CrashLoopBackOff? | Inspect previous logs, events, command, probes, config, resource limits. |
| Service unreachable? | Check endpoints/selectors, readiness, ports, DNS, policy and routing. |
| Rollback after migration? | Use backward-compatible expand/contract migration; plan restore and data integrity. |
| SLO vs SLA? | SLO internal target; SLA agreement and consequences; SLI measurement. |
| Canary vs blue-green? | Canary gradually shifts traffic; blue-green switches between environments. |
| Secret leak? | Revoke/rotate first, assess scope, audit usage, remove from history as appropriate. |
| Cloud cost spike? | Identify account/service/tag/time, stop approved waste, inspect egress and scaling. |

Senior scenarios: design private multi-AZ deployment, safe pipeline with OIDC, multi-tenant cluster RBAC, GitOps recovery, zero-downtime release, regional disaster recovery and platform golden path. For every design discuss security, failure domains, cost and measurable SLOs.
