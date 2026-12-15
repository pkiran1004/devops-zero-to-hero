# Lab 05: Error budget and incident review

From repo root run `python3 learning/academy/examples/slo.py --total 100000 --failed 250 --target 99.9`. Expected availability 99.750%, allowed errors 100, burn rate 2.5x. Compare 25 errors and 0 errors. Model a 30-day window: 99.9% time-based availability permits 43.2 minutes downtime, but request-based budgets are not interchangeable. A 2.5x burn would consume a fresh budget in 12 days if sustained uniformly.

Incident exercise: simulate loss of localhost server from lab 01. Record detection, impact, mitigation, recovery and verification. Use [incident template](../templates/INCIDENT.md). Acceptance: correctly identify SLI denominator, budget and burn; action owners and follow-up dates; no blame or fabricated evidence.
