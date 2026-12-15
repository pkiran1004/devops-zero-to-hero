# Free resource directory
Free reading does not imply free compute, certification or unlimited hosted labs. Verify current terms before enrolling. Official docs first; community tutorials second. No third-party course content is copied.

## DevOps foundations
- Design a manual release checklist with rollback and approval; compare lead time and recovery time.

## Linux administration
- In a disposable VM inspect systemctl status, journalctl, lsblk and ss; explain a disk-full incident without filling the disk.

## Networking and HTTP
- Try port 8081, compare connection refusal with HTTP 404, use getent hosts and dig if installed; draw DNS-to-backend request path.

## Git and collaboration
- Create divergent edits on separate branches, resolve conflict, revert a commit and explain each operation.

## Bash and Python automation
- Build a disk usage report with configurable threshold, test invalid inputs and document exit codes.

## Builds and artifacts
- Compare Maven lifecycle, npm ci and Python wheels; modify archive and verify checksum failure.

## Docker and Compose
- Build a non-root image, add a health check and run a two-service Compose stack. Diagnose a port collision.

## CI/CD pipelines
- Make one test fail, inspect pipeline output, restore and compare build artifacts; design manual production approval.

## Cloud fundamentals and AWS
- Draw multi-AZ VPC with public load balancers and private workloads. Optional AWS Educate sandbox: inspect IAM and storage; never create paid resources without approval.

## Azure and Google Cloud
- Use free learning modules to design equivalent private workloads; compare role scope, ingress, egress and cost; no actual provisioning required.

## Terraform and OpenTofu
- Change input, review plan, explore state list, refactor into a module; never commit state or plans.

## Ansible configuration management
- Add a template and handler in a disposable VM; compare check mode and actual execution.

## Kubernetes fundamentals
- Scale to 3 replicas, delete a pod and observe replacement; test port-forward in a separate terminal.

## Advanced Kubernetes
- Inject failed readiness, resource pressure and bad selectors in a local cluster; record events and resolution.

## Helm and Kustomize
- Override replicas and image, render two environments, compare diff; optionally install into a dedicated local namespace.

## GitOps and release engineering
- Install Argo CD using official local-cluster guide, connect a fork containing the manifest, sync and revert a replica change; avoid automatic prune initially.

## Observability
- Graph up and scrape duration; stop a monitored target, observe alert behavior, create a dashboard and explain cardinality.

## DevSecOps
- Generate SBOM with Syft, scan an image using Trivy, document severity and remediation; study Cosign and Kyverno on local samples.

## SRE and incidents
- Simulate a local service outage, measure recovery time, write timeline, impact, root cause and prevention; draft a burn-rate alert.

## Databases and disaster recovery
- Restore to a separate database, compare row counts, document RPO/RTO and design a rollback-safe migration.

## Platform engineering and FinOps
- Design a service template with owner, SLO, CI, security and cost limits; compare mesh versus no mesh.

## Additional practice and courses
- https://training.linuxfoundation.org/ — search free LFS101, LFS158 and LFS162 courses; certificates may cost.
- https://labs.iximiuz.com/ — selected free labs, account/limits may apply.
- https://github.com/bregman-arie/devops-exercises — practice questions.
- https://github.com/MichaelCade/90DaysOfDevOps — community learning journey.
- https://github.com/kelseyhightower/kubernetes-the-hard-way — advanced cluster internals; may require infrastructure.
- https://www.freecodecamp.org/ — free courses and videos.
- https://www.youtube.com/@TechWorldwithNana — free public videos.
- https://www.youtube.com/@AbhishekVeeramalla — free public DevOps lessons.
- https://www.youtube.com/@JeffGeerling — Ansible and homelab videos.
- https://github.com/cncf/curriculum — exam objectives, exams are generally paid.
- https://github.com/EbookFoundation/free-programming-books — additional free books.

Research discovery: https://sosc.org.in/resources/cloud-devops/ and https://opsbreakfix.com/labs/ . Individual availability was not exhaustively audited. Prefer local labs when hosted quotas or billing are unclear.
