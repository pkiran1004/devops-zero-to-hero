# Lab 12: GitOps and recovery game day

Prerequisites: dedicated kind-dzh and a personal fork. Use Argo CD official getting-started guide https://argo-cd.readthedocs.io/en/stable/getting_started/; review manifests before install and keep access local. Create a scoped application targeting a dedicated namespace with source path learning/examples/k8s in your fork. Use manual sync initially; avoid automatic prune.

1. Sync known-good revision, inspect status, record commit and verify rollout.
2. Change replicas in fork and sync. Manually change replica count in lab cluster; observe drift and reconcile.
3. Commit an invalid image tag in fork, sync and inspect events; revert Git commit and sync.
4. Export desired config from Git and note that data, identity and external secrets need separate recovery.
5. Simulate cluster replacement with another disposable local cluster if hardware permits; restore config and separately restore sample database using lab 06. Measure recovery time.
6. Delete only lab application/namespace/cluster after confirming context. Revoke any temporary fork credentials.

Acceptance: demonstrate desired-state recovery, record revision, time and remaining gaps. If controller install is unavailable, perform a tabletop and label as design-only. Never claim real regional failover from local clusters.
