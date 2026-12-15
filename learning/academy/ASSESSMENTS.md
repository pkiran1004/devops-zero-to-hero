# Level assessments and gates

| Level | Suggested timebox | Practical test |
|---|---|---|
| Foundation | 90 min | Build and troubleshoot a local Linux service, use Git and write a tested script. |
| Junior | 120 min | Containerize an app, run CI and explain an AWS deployment without exposing credentials. |
| Intermediate | 180 min | Provision local IaC, deploy Kubernetes, configure release automation and observability. |
| Advanced | 240 min | Design secure multi-environment delivery, troubleshoot failures, measure SLOs and demonstrate rollback and restore. |
| Senior | 300 min | Design multi-team platform, capacity and DR, lead incident exercises, define measurable controls and coach engineers. |
| Architect | 360 min | Present architecture decisions, migration plan, security and cost controls, delivery metrics and phased adoption. |

## Scoring (100)
Correctness 25; reproducibility 20; diagnosis and evidence 20; security and safety 15; recovery and cleanup 10; explanation and tradeoffs 10. Pass at 80 with all safety gates. Never use production access or real secrets. Critical failures: leaking credentials, unauthorized scans, destructive changes outside sandbox, unreviewed cloud charges, claiming unsupported test results. Repeat failed sections.

## Assessment method
Use a fresh isolated environment, read official docs as needed, record elapsed time and evidence. First attempt without a walkthrough; use hints only after recording a hypothesis. For senior gates use a second reviewer to challenge assumptions. Architecture exercises require ADR, failure modes, access model, RTO/RPO, cost assumptions and migration/rollback criteria. Assess judgment, not tool memorization.
