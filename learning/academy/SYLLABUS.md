# Competency-based syllabus

This is an independent learning curriculum. Experience bands are suggested, not hiring guarantees or industry-wide standards. Start at the first level whose exit assessment you cannot pass. All core exercises are local-first, with optional cloud extension; use dedicated sandbox only. Paid certification exams and hosted compute are not required. Read [setup](../SETUP.md) before using any command.

## Full 32-module syllabus

### 01 — DevOps & delivery foundations (level 01)
- **Required topics:** SDLC, Agile, Scrum, Kanban, CI/CD, trunk-based development, environments, artifact promotion, feedback loops, DORA, change management.
- **Practical deliverable:** Draw commit-to-production flow and identify gates; model failure and rollback.
- **Study guide:** [module 01](modules/01.md)
- **Free references:** https://dora.dev/ · https://12factor.net/

### 02 — Linux and OS engineering (level 01)
- **Required topics:** FHS, GNU commands, users/groups, ACLs, sudo, PAM overview, systemd, journal, procfs, processes, signals, scheduling, memory, swap, disks, mounts, LVM, inodes, SSH, cron, SELinux/AppArmor, namespaces, cgroups.
- **Practical deliverable:** Investigate high load, deleted open files, failed service, permission issue and inode exhaustion using a disposable VM.
- **Study guide:** [module 02](modules/02.md)
- **Free references:** https://linuxupskillchallenge.org/ · https://man7.org/linux/man-pages/ · https://sadservers.com/

### 03 — Networking and web infrastructure (level 01)
- **Required topics:** OSI, TCP/IP, subnetting, IPv6, routes, NAT, ARP, DNS, DHCP, HTTP/1.1–3, TLS, PKI, reverse proxy, L4/L7 LB, firewalls, VPN, latency, MTU, sockets, packet captures.
- **Practical deliverable:** Trace a local HTTP request with curl, ss, dig and tcpdump; explain 502 vs 504 and TLS hostname errors.
- **Study guide:** [module 03](modules/03.md)
- **Free references:** https://beej.us/guide/bgnet/ · https://www.cloudflare.com/learning/ · https://www.wireshark.org/docs/

### 04 — Git, GitHub and source control (level 01)
- **Required topics:** Object model, index, refs, HEAD, branches, conflict resolution, rebase, merge, revert, reflog, tags, cherry-pick, signed commits, CODEOWNERS, branch protection, review workflows, release branches, monorepos.
- **Practical deliverable:** Resolve a conflict, recover a lost commit with reflog and revert a faulty change without rewriting shared history.
- **Study guide:** [module 04](modules/04.md)
- **Free references:** https://git-scm.com/book/en/v2 · https://learngitbranching.js.org/ · https://skills.github.com/

### 05 — Bash, Python and automation (level 01)
- **Required topics:** Quoting, expansions, pipes, redirects, exit status, traps, shellcheck, argparse, pathlib, JSON/YAML, logging, exceptions, retries, subprocess, REST APIs, pagination, unit tests, virtualenv, type hints.
- **Practical deliverable:** Build a health reporter with timeouts, structured logs, exit status and tests for bad inputs.
- **Study guide:** [module 05](modules/05.md)
- **Free references:** https://missing.csail.mit.edu/ · https://docs.python.org/3/tutorial/ · https://www.shellcheck.net/

### 06 — Build systems and software artifacts (level 01)
- **Required topics:** Java/Maven/Gradle, JS/npm, Python/wheels, Make, lockfiles, caches, semver, immutable versions, artifact repositories Nexus/Artifactory, checksum, SBOM.
- **Practical deliverable:** Package an app, verify integrity, reproduce build from lockfile and map artifacts to source commit.
- **Study guide:** [module 06](modules/06.md)
- **Free references:** https://maven.apache.org/guides/ · https://docs.gradle.org/ · https://packaging.python.org/

### 07 — Containers and Docker (level 02)
- **Required topics:** OCI, image manifest, layers, BuildKit, Dockerfile, multi-stage builds, Compose, registry, bind mounts, volumes, networks, capabilities, rootless, distroless, PID 1, signals, resource limits, scanning.
- **Practical deliverable:** Build a non-root image, exercise DNS between services, persist data, diagnose unhealthy container and compare image sizes.
- **Study guide:** [module 07](modules/07.md)
- **Free references:** https://docs.docker.com/ · https://opencontainers.org/ · https://podman.io/

### 08 — CI/CD implementation (level 02)
- **Required topics:** GitHub Actions, Jenkins declarative pipeline, GitLab CI, Azure Pipelines, runners, triggers, parallel jobs, matrices, cache, test reports, artifacts, environment approvals, rollback, reusable workflows, OIDC overview.
- **Practical deliverable:** Build/test/package on pull request; fail deliberately; promote a single immutable artifact and document approvals.
- **Study guide:** [module 08](modules/08.md)
- **Free references:** https://docs.github.com/en/actions · https://www.jenkins.io/doc/ · https://docs.gitlab.com/ci/

### 09 — AWS cloud foundations (level 02)
- **Required topics:** Shared responsibility, IAM policies/roles, STS, regions/AZs, EC2, EBS, S3, VPC, subnet, route table, SG/NACL, ELB, ASG, RDS, ECR, ECS, Lambda, CloudWatch, CloudTrail, billing.
- **Practical deliverable:** Design a private two-AZ application; calculate CIDRs; simulate IAM allow/deny; use AWS Educate only if free access available.
- **Study guide:** [module 09](modules/09.md)
- **Free references:** https://docs.aws.amazon.com/ · https://aws.amazon.com/education/awseducate/

### 10 — Azure and Google Cloud (level 03)
- **Required topics:** Entra/RBAC, subscriptions, resource groups, VNet, VMSS, ACR/AKS, Key Vault, Monitor; GCP projects, IAM, VPC, GCE, Cloud Run, GKE, Artifact Registry, Secret Manager, logging; service equivalences.
- **Practical deliverable:** Create comparative architectures with identity, connectivity, deployment and cost controls; choose one cloud to master.
- **Study guide:** [module 10](modules/10.md)
- **Free references:** https://learn.microsoft.com/training/ · https://cloud.google.com/docs

### 11 — Terraform / OpenTofu (level 03)
- **Required topics:** HCL, dependency graph, variables, locals, expressions, for_each, count, providers, module composition, state, locking, drift, import, moved blocks, lifecycle, test, policy, CI plans.
- **Practical deliverable:** Run local plan/apply, import an existing managed resource in a sandbox, refactor addresses, test module, handle drift safely.
- **Study guide:** [module 11](modules/11.md)
- **Free references:** https://developer.hashicorp.com/terraform/language · https://opentofu.org/docs/

### 12 — Ansible and configuration (level 03)
- **Required topics:** Inventory, facts, variable precedence, modules, templates/Jinja, roles, handlers, loops, conditionals, tags, check/diff, Vault, collections, serial rollout, dynamic inventory.
- **Practical deliverable:** Write a role that configures a disposable host; second run must be idempotent; exercise handler and check mode.
- **Study guide:** [module 12](modules/12.md)
- **Free references:** https://docs.ansible.com/

### 13 — Kubernetes workload fundamentals (level 03)
- **Required topics:** API server, etcd, scheduler, controllers, kubelet, CRI, pods, deployments, ReplicaSets, labels, selectors, namespaces, services, probes, requests/limits, config, secrets.
- **Practical deliverable:** Deploy, scale, expose, port-forward and roll back an app on kind; recreate deleted pod.
- **Study guide:** [module 13](modules/13.md)
- **Free references:** https://kubernetes.io/docs/concepts/ · https://kind.sigs.k8s.io/

### 14 — Kubernetes operations (level 03)
- **Required topics:** StatefulSet, DaemonSet, Job/CronJob, PV/PVC, storage class, CSI, ingress, Gateway API, CoreDNS, CNI, HPA, PDB, RBAC, network policy, affinity, taints, scheduling.
- **Practical deliverable:** Diagnose Pending, OOMKilled, CrashLoopBackOff, ImagePullBackOff, wrong service selector and failed readiness.
- **Study guide:** [module 14](modules/14.md)
- **Free references:** https://kubernetes.io/docs/tasks/debug/ · https://gateway-api.sigs.k8s.io/

### 15 — Helm and Kustomize (level 03)
- **Required topics:** Chart structure, values precedence, helpers, templates, release history, hooks, dependencies, lint/test, overlays, patches, generators, environment separation.
- **Practical deliverable:** Render and diff dev/prod configs, upgrade, roll back and validate manifests before apply.
- **Study guide:** [module 15](modules/15.md)
- **Free references:** https://helm.sh/docs/ · https://kubectl.docs.kubernetes.io/

### 16 — GitOps and progressive delivery (level 03)
- **Required topics:** Argo CD, Flux, desired state, reconciliation, sync, drift, health, pruning, app-of-apps, ApplicationSet, promotion, canary, blue-green, rollout analysis.
- **Practical deliverable:** Sync an app from a fork; introduce manual drift; recover using Git revert; plan controlled canary abort.
- **Study guide:** [module 16](modules/16.md)
- **Free references:** https://argo-cd.readthedocs.io/ · https://fluxcd.io/ · https://argoproj.github.io/rollouts/

### 17 — Monitoring and observability (level 03)
- **Required topics:** Prometheus, PromQL, exporters, scrape, recording and alert rules, Grafana, Loki, logs, traces, OpenTelemetry, RED/USE, cardinality, Alertmanager.
- **Practical deliverable:** Monitor a local service; create an alert, break a target, examine metrics and document recovery.
- **Study guide:** [module 17](modules/17.md)
- **Free references:** https://prometheus.io/docs/ · https://opentelemetry.io/docs/ · https://grafana.com/tutorials/

### 18 — DevSecOps and supply chain (level 04)
- **Required topics:** Threat model, least privilege, SAST/SCA/DAST, secrets scan, SBOM, CVEs, signing, attestations, SLSA, Cosign, Trivy, OIDC, Vault, policy as code, exception expiry.
- **Practical deliverable:** Scan local app and image, generate SBOM, triage findings, enforce policy in audit mode then deny; document exceptions.
- **Study guide:** [module 18](modules/18.md)
- **Free references:** https://slsa.dev/ · https://docs.sigstore.dev/ · https://trivy.dev/ · https://owasp.org/

### 19 — SRE and incident management (level 04)
- **Required topics:** SLIs/SLOs/SLAs, availability, latency percentiles, error budgets, burn rate, on-call, toil, incident roles, severity, postmortem, runbooks, capacity.
- **Practical deliverable:** Calculate SLO from request data, simulate outage, write timeline and blameless postmortem with tracked actions.
- **Study guide:** [module 19](modules/19.md)
- **Free references:** https://sre.google/workbook/table-of-contents/ · https://sre.google/books/

### 20 — Data services and DR (level 04)
- **Required topics:** SQL transactions, isolation, indexes, replication, Redis, queues, idempotent consumer, backups, PITR, restore, RTO/RPO, migration expand/contract, encryption.
- **Practical deliverable:** Restore database to separate location, verify data, measure RTO, model lost writes and test backward-compatible schema change.
- **Study guide:** [module 20](modules/20.md)
- **Free references:** https://www.postgresql.org/docs/ · https://redis.io/docs/ · https://www.rabbitmq.com/docs

### 21 — Production cloud architecture (level 04)
- **Required topics:** AWS Organizations, account boundaries, IAM federation, permission boundaries, SCP, private endpoints, Transit Gateway concepts, multi-AZ, EKS/ECS, ECR, KMS, CloudTrail, WAF, autoscaling, cost budgets.
- **Practical deliverable:** Write ADR comparing ECS/EKS/serverless; design private workload with OIDC delivery, audit logs, HA and cost estimates.
- **Study guide:** [module 21](modules/21.md)
- **Free references:** https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html · https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02.html

### 22 — Advanced pipeline engineering (level 04)
- **Required topics:** Ephemeral runners, self-hosted isolation, workflow reuse, dependency caching, test pyramids, contract tests, parallelism, trusted artifacts, provenance, gated deployments, feature flags, rollback.
- **Practical deliverable:** Implement fail-fast test gate, checksummed artifact, promotion simulation and negative tests; assess untrusted PR and credential threats.
- **Study guide:** [module 22](modules/22.md)
- **Free references:** https://docs.github.com/en/actions/security-for-github-actions · https://www.jenkins.io/doc/book/pipeline/ · https://slsa.dev/

### 23 — Kubernetes production security and reliability (level 04)
- **Required topics:** Pod Security Standards, admission control, securityContext, RBAC, service accounts, workload identity, seccomp, read-only root, NetworkPolicy, quotas, topology spread, disruption budgets, node drains, upgrades, backup.
- **Practical deliverable:** Deploy restricted workload; verify RBAC positive/negative checks, safe eviction plan and recovery; check CNI policy enforcement separately.
- **Study guide:** [module 23](modules/23.md)
- **Free references:** https://kubernetes.io/docs/concepts/security/ · https://kubernetes.io/docs/tasks/administer-cluster/ · https://github.com/cncf/curriculum

### 24 — Performance and troubleshooting (level 04)
- **Required topics:** USE/RED, p50/p95/p99, Little's Law, CPU throttling, I/O wait, heap/GC, connection pools, timeout, retries with jitter, load shedding, profiling, load test, baseline and regression.
- **Practical deliverable:** Generate controlled local load, report percentiles/error rate, isolate bottleneck, rerun and compare evidence.
- **Study guide:** [module 24](modules/24.md)
- **Free references:** https://www.brendangregg.com/linuxperf.html · https://grafana.com/docs/k6/latest/ · https://sre.google/books/

### 25 — Distributed systems and service mesh (level 05)
- **Required topics:** Consistency, availability and partitions, quorum, consensus concepts, replication, sharding, queues, outbox, idempotency, circuit breaker, backpressure, mTLS, service discovery, mesh sidecars/ambient.
- **Practical deliverable:** Model duplicate delivery and idempotency; draw failure domains and choose mesh only with measurable benefit.
- **Study guide:** [module 25](modules/25.md)
- **Free references:** https://istio.io/latest/docs/ · https://www.envoyproxy.io/docs/envoy/latest/

### 26 — Platform engineering (level 05)
- **Required topics:** Internal developer platform, golden paths, developer portal, Backstage, scaffolding, service catalog, ownership, self-service, platform as product, templates, scorecards, developer experience.
- **Practical deliverable:** Design service onboarding template with ownership, CI, observability and security; measure time to first deploy.
- **Study guide:** [module 26](modules/26.md)
- **Free references:** https://backstage.io/docs/ · https://tag-app-delivery.cncf.io/

### 27 — FinOps and capacity (level 05)
- **Required topics:** Allocation, tags, unit economics, budgets, anomaly detection, rightsizing, autoscaling, spot tradeoffs, reservations, storage lifecycle, egress, chargeback, forecast.
- **Practical deliverable:** Compare workload cost scenarios, estimate unit cost per request and design cost alerts; use fictional pricing for local exercise.
- **Study guide:** [module 27](modules/27.md)
- **Free references:** https://www.finops.org/framework/ · https://aws.amazon.com/pricing/

### 28 — Multi-cluster and disaster recovery (level 05)
- **Required topics:** Multi-region patterns, active-passive vs active-active, cluster fleet management, identity federation, GitOps per cluster, backup/restore, DNS failover, split-brain, game days.
- **Practical deliverable:** Use two local kind clusters sequentially or concurrently if RAM permits; deploy same config and recover from one lost cluster; measure RTO/RPO.
- **Study guide:** [module 28](modules/28.md)
- **Free references:** https://velero.io/docs/ · https://kubernetes.io/docs/ · https://fluxcd.io/

### 29 — Operational leadership and compliance (level 05)
- **Required topics:** Incident command, escalation, ownership, threat modeling, audit evidence, access reviews, separation of duties, change controls, vendor risk, SLO negotiation, coaching.
- **Practical deliverable:** Run tabletop incident; build control-to-evidence map and action tracker; distinguish technical controls from compliance certification.
- **Study guide:** [module 29](modules/29.md)
- **Free references:** https://sre.google/workbook/table-of-contents/ · https://www.nist.gov/cyberframework

### 30 — Enterprise architecture and migration (level 06)
- **Required topics:** Architecture principles, landing zones, hybrid networking, tenant isolation, migration waves, strangler pattern, build vs buy, resilience tiers, data sovereignty, exit strategy.
- **Practical deliverable:** Write migration proposal with dependencies, milestones, fallback, risks and measurable success; defend tradeoffs.
- **Study guide:** [module 30](modules/30.md)
- **Free references:** https://docs.aws.amazon.com/prescriptive-guidance/ · https://learn.microsoft.com/azure/cloud-adoption-framework/

### 31 — Engineering strategy and governance (level 06)
- **Required topics:** Operating model, standards, paved roads, policy-as-code governance, change portfolio, supply chain risk, scorecards, DORA and SLO measurement, roadmap, stakeholder alignment.
- **Practical deliverable:** Create quarterly platform roadmap and ADR portfolio; define guardrails, exceptions, accountable owners and review cadence.
- **Study guide:** [module 31](modules/31.md)
- **Free references:** https://dora.dev/ · https://www.finops.org/framework/ · https://sre.google/workbook/

### 32 — Specializations: MLOps, serverless and emerging tools (level 06)
- **Required topics:** Model tracking, data lineage, model deployment, monitoring/drift, serverless event-driven architecture, edge overview, AIOps limitations, AI-assisted DevOps safety, human approval.
- **Practical deliverable:** Design model release with versioned data/model, quality gate and rollback; contrast serverless and containers; never upload employer data to unauthorized tools.
- **Study guide:** [module 32](modules/32.md)
- **Free references:** https://mlflow.org/docs/ · https://www.kubeflow.org/docs/ · https://opentelemetry.io/docs/
