# Lab 04: Restricted workloads and RBAC

Local kind-dzh only. Run from repo root:
```bash
set -e
[ "$(kubectl config current-context)" = kind-dzh ] || exit 1
kubectl create namespace academy-sec
kubectl label namespace academy-sec pod-security.kubernetes.io/enforce=restricted
kubectl -n academy-sec create serviceaccount reader
kubectl -n academy-sec create role pod-reader --verb=get,list --resource=pods
kubectl -n academy-sec create rolebinding read-pods --role=pod-reader --serviceaccount=academy-sec:reader
kubectl auth can-i list pods -n academy-sec --as=system:serviceaccount:academy-sec:reader
kubectl auth can-i delete pods -n academy-sec --as=system:serviceaccount:academy-sec:reader || true
kubectl -n academy-sec run unsafe --image=nginx:alpine --dry-run=server -o yaml || true
kubectl -n academy-sec apply -f learning/academy/examples/restricted-pod.yaml
kubectl -n academy-sec wait --for=condition=Ready pod/restricted --timeout=180s
kubectl -n academy-sec get pod restricted
kubectl delete namespace academy-sec
```
Expected list yes, delete no, unsafe pod rejected by restricted admission, safe pod Ready. If unsafe pod is admitted, investigate namespace labels/admission version; do not claim a passing control. RBAC checks use local administrator impersonation only. NetworkPolicy is a separate exercise requiring supported CNI.
