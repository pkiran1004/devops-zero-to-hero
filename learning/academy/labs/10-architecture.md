# Lab 10: Production cloud architecture case

Scenario: a public API needs 99.9% monthly request success, expected 100 requests/sec, private app instances, database recovery within 60 minutes with at most 15 minutes data loss. These are fictional requirements. No cloud deployment needed.

1. Draw users → DNS/TLS → public load balancer → private workloads across two AZs → database; include egress, telemetry and backups.
2. Compare ECS, EKS and serverless using operational ownership, scale, workload constraints and cost. Choose one and justify.
3. Define IAM roles for build, deploy and runtime. Use short-lived credentials; define audit and secret rotation.
4. Specify health checks, autoscaling, rollback, migration, backup cadence and restore test.
5. Explain AZ failure, region failure, dependency outage and compromised credential. Include mitigation and residual risk.
6. Estimate cost with documented assumptions, not invented live prices. Write [ADR](../templates/ADR.md).

Acceptance: network path, least privilege, single points of failure, RTO/RPO feasibility, measurable SLO, rollback triggers and cost assumptions. Multi-AZ alone does not solve regional DR.
