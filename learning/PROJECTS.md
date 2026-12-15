# Portfolio projects
All projects can use a local environment. For each submit source, architecture diagram, README, test output, screenshots with secrets removed, failure reproduction, rollback and cleanup instructions.

## 1. Linux health reporter
Write Bash and Python variants reporting filesystem usage, memory and service status. Add CLI threshold validation and tests. Verify exit status for normal and exceeded thresholds; schedule locally with cron in a VM and remove the job after testing.

## 2. Containerized HTTP service
Use examples/app. Run `python3 -m unittest -v` in that directory; build `docker build -t dzh-app:local .`; start `docker run --rm -d --name dzh-app -p 127.0.0.1:8000:8000 dzh-app:local`; test `curl -fsS http://127.0.0.1:8000/health`; stop `docker stop dzh-app`. Extend with logs, non-root identity, image scanning and Compose.

## 3. CI/CD
Fork repository, copy examples/ci/github-actions.yml to .github/workflows/ci.yml in your fork. Review action versions and pin trusted SHAs for production. Verify passing and failing tests, build an artifact tagged with commit SHA, protect main, document approvals and rollback. Compare Jenkins and GitLab alternatives provided.

## 4. IaC + configuration
Use local Terraform resource and Ansible playbook; add variables, outputs, validation and idempotence. Demonstrate plan, apply, drift discussion, destroy and check-mode. Cloud extension is optional.

## 5. Kubernetes GitOps
Create dedicated kind cluster and namespace. Apply examples/k8s/deployment.yaml; wait for rollout; port-forward service; scale, break image, recover. Connect Argo CD to your fork using official getting-started instructions. Promote a change through Git, revert it, delete the application and local cluster when done.

## 6. Reliability and security capstone
Combine project 2–5: test, build, scan, deploy, observe, alert, simulate failure, restore, write blameless postmortem. Use Prometheus example then instrument application using OpenTelemetry or a metrics library. Define 99.9% request success SLO; specify sampling window. Produce threat model, SBOM, image provenance plan, restore evidence and incident runbook. Use only local or approved sandboxes.

## Assessment (100 points)
Functionality 25, reproducibility 20, testing 15, security 15, observability and recovery 15, documentation 10. A passing project needs reproducible setup and cleanup and no exposed credentials. Aim for 80+ and explain trade-offs in an interview.
