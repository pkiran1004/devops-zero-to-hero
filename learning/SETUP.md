# Setup and safety
Use Ubuntu in a disposable VM or WSL2 on Windows (https://learn.microsoft.com/windows/wsl/install), macOS with compatible tools, or https://killercoda.com/ for time-limited browser labs. Recommended local machine: 8–16 GB RAM, 30 GB free disk. Start with Linux and Git; install other tools only as needed.

On Ubuntu: 
```bash
sudo apt update
sudo apt install git curl python3 python3-venv iproute2 dnsutils make
mkdir -p ~/devops-lab
 git --version
python3 --version
```

Install Docker using https://docs.docker.com/engine/install/ (Docker group membership effectively grants root privileges), kubectl using https://kubernetes.io/docs/tasks/tools/, kind from https://kind.sigs.k8s.io/docs/user/quick-start/, Helm from https://helm.sh/docs/intro/install/, Terraform from https://developer.hashicorp.com/terraform/install, Ansible from https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html and Trivy from https://trivy.dev/.

Create a dedicated cluster with `kind create cluster --name dzh`; verify `kubectl config current-context` equals kind-dzh before Kubernetes labs. Remove with `kind delete cluster --name dzh` only when finished. Never use production contexts. Use localhost bindings, fake data and dedicated sandbox accounts. Never commit keys, .env, state or plan files. Cloud labs are optional: free tiers may require cards, expire or incur charges; budgets are alerts, not spending caps. Prefer no-cloud exercises. Before cloud practice inspect pricing, obtain approval and delete all resources including disks, IPs, snapshots and load balancers afterwards.

For each tool record its version and check official compatibility guidance. Examples use floating container tags for accessibility; pin verified versions/digests for reproducible production work.
