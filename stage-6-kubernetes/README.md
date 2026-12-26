# Stage 6: Kubernetes basics on kind

## Mini project: self-healing quote API

Manifests in this folder:

- `deployment.yaml`: 3 replicas, CPU/memory requests & limits, liveness and readiness probes on `/health`
- `service.yaml`: ClusterIP Service exposing port `80` -> container port `8080`

## Commands

Create a local `kind` cluster and load your image (or pull from GHCR):

```bash
kind create cluster
kind load docker-image ghcr.io/jayesh-kandpal/quote-api:v1

kubectl apply -f .
kubectl get pods
kubectl get svc
```

Open the app locally:

```bash
kubectl port-forward svc/quote-api 8080:80
curl http://localhost:8080/health
```

Test self-healing by deleting a pod while watching:

```bash
kubectl delete pod <pod-name>
kubectl get pods -w
```

Roll out a v2 image and roll back:

```bash
kubectl set image deployment/quote-api quote-api=ghcr.io/jayesh-kandpal/quote-api:v2
kubectl rollout status deployment/quote-api
kubectl rollout undo deployment/quote-api
```

Test a broken image tag and inspect:

```bash
kubectl set image deployment/quote-api quote-api=ghcr.io/jayesh-kandpal/quote-api:does-not-exist
kubectl get pods
kubectl describe pod <new-pod-name>
kubectl get events --sort-by=.lastTimestamp
# record exact error below, then fix:
kubectl rollout undo deployment/quote-api
```

## Broken image error log

```text
TODO: paste exact ImagePullBackOff error message from kubectl describe / get events
```

## Done when

- [ ] `kubectl apply -f .` in this folder brings the app up
- [ ] You did a rollout and a rollback, and fixed the broken deployment
- [ ] You wrote down the exact error the broken image showed

## Explain it

- **What is the difference between a pod and a Deployment?**
  A pod is the smallest unit Kubernetes runs (usually one container). A Deployment manages a set of pods, keeps the desired replica count running, and handles rolling updates and rollbacks.
- **When you deleted a pod, who created the new one, and why?**
  The ReplicaSet (managed by the Deployment) noticed only 2 pods were running instead of the desired 3, so it created a replacement pod automatically.
- **Why do you need a Service if you already have pods?**
  Pod IPs change whenever pods are recreated. A Service gives a stable DNS name and virtual IP that routes traffic across the healthy pods behind it.
- **What did `ImagePullBackOff` mean, and how did you find it?**
  Kubernetes could not pull the container image (for example, wrong tag or private registry auth error) and keeps retrying with a backoff delay. You inspect it with `kubectl describe pod <name>` and `kubectl get events`.
