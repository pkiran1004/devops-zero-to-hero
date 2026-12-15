# Scenario interview bank

For each scenario respond with clarification, hypothesis, evidence, safe mitigation, verification and prevention. Use examples from actual work or label simulated work honestly.

## 01 DevOps & delivery foundations
**Question:** What is the difference between delivery and deployment? Describe a feedback loop and a measurable improvement.

**Answer guide:** Continuous delivery differs from deployment: delivery leaves production release as a decision, deployment automates that decision. Track flow and instability together, not as individual performance quotas. A failed test must stop promotion. Rollback should deploy the last known good artifact, not rebuild from an old branch.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 02 Linux and OS engineering
**Question:** A service fails after restart and the disk looks full. Which evidence distinguishes configuration error, inode pressure and deleted-open files?

**Answer guide:** Load average includes runnable and uninterruptible tasks on Linux; high load alone does not prove CPU saturation. Files can remain allocated after unlink while descriptors are open. A directory needs execute permission for traversal. Use uptime, vmstat 1 5, free -h, df -h, df -i, du, ps, ss and journalctl. Check deleted files with lsof +L1 if available. Never fill the host disk for practice.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 03 Networking and web infrastructure
**Question:** Explain how DNS, TCP, TLS and HTTP cooperate. How do SGs differ from NACLs in AWS?

**Answer guide:** A CIDR prefix determines network bits; routes choose destinations by longest prefix match. TLS validates identity and encryption before HTTP. 502 usually indicates invalid upstream response; 504 indicates upstream timeout. Run curl -v to a local server; check ss -ltn and getent hosts. Compare refused connection, timeout and 404. Use packet capture only on your own lab.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 04 Git, GitHub and source control
**Question:** When should a team choose merge, squash, rebase or revert?

**Answer guide:** HEAD points to a checked-out ref or commit; the index is the next snapshot. Rebase creates new commit identities; revert preserves shared history. Reflog is local recovery metadata, not remote backup. In a sandbox branch intentionally create conflicting edits; inspect git status and git diff; resolve, stage and commit. Use git reflog to locate previous commit; create a recovery branch.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 05 Bash, Python and automation
**Question:** How would you make a deployment script idempotent, observable and safe to retry?

**Answer guide:** Shell word splitting and glob expansion make unquoted inputs unsafe. Python subprocess with a list avoids shell interpolation. Retries should be bounded and only applied to appropriate operations. Test happy path, missing input, malformed JSON and timeout; check exit status. Avoid shell=True and credentials in logs.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 06 Build systems and software artifacts
**Question:** Explain why promote-once is safer than rebuilding per environment.

**Answer guide:** A build artifact is distinct from a source revision. A lockfile specifies dependency resolution; checksum detects change but does not establish publisher identity. Provenance records build inputs and process. Build twice from controlled inputs and compare digests; investigate timestamps if archives differ. Verify checksum and show tampering detection.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 07 Containers and Docker
**Question:** How do layers, multi-stage builds, non-root identity and health checks improve deployments?

**Answer guide:** Containers isolate processes using namespaces and control resource use through cgroups; they are not separate kernels. A volume survives container replacement; image layers should never contain secrets. Inspect docker logs, inspect, stats and network inspect. Bind published ports to loopback; stop only your own named containers.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 08 CI/CD implementation
**Question:** Design CI/CD with parallel tests, OIDC credentials and a production approval.

**Answer guide:** A pipeline is a graph of jobs with controlled inputs and artifacts. Cache is an optimization, not a trusted artifact store. Untrusted PRs must not receive deployment credentials. Use examples/ci templates in your fork. Change a test to fail, verify build is blocked, restore test. Avoid enabling deploy jobs against real environments.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 09 AWS cloud foundations
**Question:** Explain why a public subnet does not automatically make an EC2 instance reachable.

**Answer guide:** IAM authorization evaluates applicable policies and explicit deny wins. Security groups are stateful; network ACLs are stateless. Private workloads need controlled egress and do not require public IPs. Use CIDR calculator locally; draw two-AZ subnet routes and SG relationships. Optional AWS sandbox only after cost review.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 10 Azure and Google Cloud
**Question:** How would you migrate an AWS service to Azure or GCP without copying provider-specific assumptions?

**Answer guide:** Identity scopes differ across providers. Match service capability rather than assuming exact equivalents. Choose a primary provider; learn other providers comparatively. Map identity, network, compute, registry, Kubernetes, secrets, monitoring and budget across providers.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 11 Terraform / OpenTofu
**Question:** How do you recover from state drift, failed apply or accidental address changes?

**Answer guide:** Terraform builds a dependency graph and state maps resource addresses to real objects. State and saved plans may contain secrets; use protected backends and review plans before applying. Use existing local example. Add variable validation, an output and a test; run fmt, validate, plan, apply and destroy. Never force-unlock another active run.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 12 Ansible and configuration
**Question:** How do roles, handlers and serial rollout improve safe configuration management?

**Answer guide:** Ansible modules describe desired state; handlers run on change. Variables have precedence rules; avoid using shell when a purpose-built module exists. Run existing local playbook twice; second changed count should be zero. Modify expected content and use check/diff.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 13 Kubernetes workload fundamentals
**Question:** What happens after kubectl apply of a Deployment? Explain control plane to container.

**Answer guide:** Controllers reconcile actual resources with desired state. Services target pods via selectors and EndpointSlices. A readiness failure removes a pod from normal service endpoints, not necessarily restarts it. Use dedicated kind cluster; inspect rollout, describe, logs, endpointslices and events. Change replicas and restore.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 14 Kubernetes operations
**Question:** How would you debug a pod that is Running but unreachable from a Service?

**Answer guide:** Requests drive scheduling, limits constrain resource use. PersistentVolumes have lifecycle and access constraints. NetworkPolicy depends on a compatible CNI. Use advanced Kubernetes lab. Identify scheduling, image and readiness errors by events and logs; test service selector mismatch.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 15 Helm and Kustomize
**Question:** Compare Helm with Kustomize and explain rollback limitations for data migrations.

**Answer guide:** Helm generates manifests and tracks release history; Kustomize composes and patches raw resources. Rendering is not the same as server-side acceptance. Use helm lint/template and kubectl kustomize; compare dev/prod changes. Do not commit secret values.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 16 GitOps and progressive delivery
**Question:** How do you recover when a GitOps release is unhealthy or the controller cannot access Git?

**Answer guide:** GitOps controller reconciliation detects drift and converges to a Git revision. Automatic prune can remove resources; use scoped permissions and explicit review. Progressive delivery needs reliable metrics. Use local GitOps sandbox; fork repo, sync sample, modify replica count, revert commit. Start without automatic prune.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 17 Monitoring and observability
**Question:** How do you design a dashboard and alert for high request latency without alert fatigue?

**Answer guide:** Counter rates describe change per second; gauges describe current values. High-cardinality labels increase cost. Distributed tracing connects spans via propagated context. Run monitoring example; query up and rate where appropriate, create alert, stop target and observe recovery. Avoid user IDs in metric labels.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 18 DevSecOps and supply chain
**Question:** How would you prevent an untrusted build from deploying even if a vulnerability scan passes?

**Answer guide:** SBOM lists components; vulnerability scans match known issues; signature verifies identity/integrity under a trust policy; provenance describes how artifact was built. These controls complement rather than replace one another. Run local scan, inspect finding and choose fix, mitigation or time-bound exception. Never use actual secrets to test scanning.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 19 SRE and incident management
**Question:** What should happen when an error budget is exhausted?

**Answer guide:** SLI is measurement; SLO target; SLA contractual commitment. A burn rate compares observed error rate with allowed error rate. High burn can exhaust a long-window budget quickly. Use SLO lab and incident template; calculate error budget and test action thresholds. Track corrective actions with owners.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 20 Data services and DR
**Question:** How do you perform zero-downtime schema migration and verify restore?

**Answer guide:** Replication copies changes including accidental deletion; a backup provides independent recovery point. RPO measures tolerable data loss, RTO tolerable recovery time. Expand/contract protects mixed app versions. Run SQLite backup/restore lab; verify counts and recovery time; discuss consistency and encryption for real databases.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 21 Production cloud architecture
**Question:** Design an AWS service for high availability with secure deployment and a budget.

**Answer guide:** Multi-AZ addresses AZ failures but not all regional failures. Private connectivity, least privilege, logging and immutable delivery are separate controls. Prefer managed services when operational tradeoffs justify them. Use architecture case lab, with network flow table, IAM model, failover and cost assumptions; do not provision cloud resources by default.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 22 Advanced pipeline engineering
**Question:** How do you securely promote the same artifact across dev, staging and prod?

**Answer guide:** Separate build trust from deployment authority. Verify artifact digest/provenance at promotion; ephemeral isolated runners reduce persistence risk. Feature flag rollback differs from binary rollback. Run artifact promotion lab. Introduce a failed test and changed digest; show both blocked. Design short-lived OIDC trust scoped to repository and environment.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 23 Kubernetes production security and reliability
**Question:** A node drain stalls and pods are Pending. How do you diagnose and safely resume?

**Answer guide:** Pod Security admission sets workload restrictions; RBAC governs API permissions; NetworkPolicy governs supported network paths. PDB covers voluntary disruptions and does not guarantee availability during all failures. Use restricted namespace lab and RBAC checks. Plan rolling upgrade respecting PDB, backups, compatibility and maintenance window.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 24 Performance and troubleshooting
**Question:** How do you distinguish CPU saturation, lock contention, network latency and downstream bottleneck?

**Answer guide:** Averages hide tail latency; percentiles need adequate samples. Unbounded retries amplify load. CPU saturation, throttling and I/O delay require different evidence. Run local performance lab twice with different concurrency, compare throughput and p95, identify confounders.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 25 Distributed systems and service mesh
**Question:** Why is exactly-once processing difficult end to end?

**Answer guide:** Distributed systems must handle duplicate requests, partial failure and uncertain outcomes. Idempotency keys and bounded retries reduce side effects. A mesh adds operational cost and does not replace app resilience. Run local duplicate-event lab; explain transaction boundary. Design service-to-service identity and timeout budget.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 26 Platform engineering
**Question:** What would you standardize, and how would you allow justified exceptions?

**Answer guide:** A platform is a product for internal users, not only a portal. Golden paths combine service templates, ownership and automated controls; adoption and time-to-value are outcomes. Use platform case lab; define self-service contract, catalog metadata and feedback metrics.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 27 FinOps and capacity
**Question:** When would you choose spot, on-demand or reserved capacity, and why?

**Answer guide:** Unit cost links spend to delivered value. Rightsizing and commitments require usage evidence; budgets are notifications rather than hard caps in many services. Use cost-model lab with fictional rates; compare baseline and proposed spend including egress and redundancy.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 28 Multi-cluster and disaster recovery
**Question:** Design regional failover when writes must remain consistent.

**Answer guide:** Active-active designs increase coordination and data-consistency complexity. Failover requires identity, configuration, state and DNS readiness. Restore tests are more useful than untested backup claims. Use DR tabletop, then optionally two local clusters. Verify restore and quantify recovery time and data loss.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 29 Operational leadership and compliance
**Question:** How do you reduce incident impact while preserving evidence and communicating uncertainty?

**Answer guide:** Incident command separates coordination from technical mitigation. Compliance requires evidence and organizational processes; a scanner cannot certify compliance. Run incident tabletop; assign commander, communications and operations. Map access review and release approval to evidence.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 30 Enterprise architecture and migration
**Question:** How would you migrate a legacy application with strict uptime and audit obligations?

**Answer guide:** Migration requires dependency mapping, data movement, rollback limits and phased validation. An ADR records context, options, decision and consequences. Use enterprise case lab; present three migration waves with exit criteria and explicit rollback triggers.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 31 Engineering strategy and governance
**Question:** How would you align security, developer productivity and reliability across teams?

**Answer guide:** Governance should make safe behavior easy with measurable guardrails. Engineering metrics are system-level signals, not rankings of individuals. Create platform strategy with adoption, reliability, lead time and cost metrics; establish exception review.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?

## 32 Specializations: MLOps, serverless and emerging tools
**Question:** How would you handle model drift and safely roll back a model independent of app code?

**Answer guide:** Model delivery versions code, data and model artifact separately; model quality gates differ from software tests. Serverless trades infrastructure management for event semantics, quotas and provider constraints. Write model release plan with evaluation, canary, rollback and data privacy; design event deduplication and dead-letter queue.

**Follow-up:** What changes under higher scale, stricter security or a failed rollback? What would you monitor?
