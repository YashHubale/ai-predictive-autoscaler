# Local AI predictive autoscaler
Educational demo: linear regression predicts synthetic traffic three steps ahead and changes actual Kubernetes workload replicas (1–4). No AWS, real traffic monitoring, production readiness or measured performance improvement is claimed.

## Docker Desktop Kind (Git Bash)
From this folder:
```bash
docker build -t predictive-autoscaler:v1 .
docker save predictive-autoscaler:v1 -o predictive-autoscaler.tar
docker exec -i desktop-control-plane ctr -n k8s.io images import - < predictive-autoscaler.tar
kubectl apply -f k8s.yaml
kubectl get pods -n predictive-demo
kubectl port-forward -n predictive-demo svc/scaler 8082:80
```
Enable Show system containers in Docker Desktop if the node container is hidden. Confirm its name with `docker ps`. Open http://localhost:8082 and keep port forwarding running. In another terminal watch `kubectl get deployments -n predictive-demo -w`. The simulated cycle changes replica targets over several minutes. Check errors with `kubectl logs -n predictive-demo deployment/scaler`. Capture dashboard and deployment screenshots after verifying actual scaling. Remove the temporary tar before pushing to GitHub. The namespace isolates this demo from the voting app.

## Cleanup
Stop port forwarding with Ctrl+C. `kubectl delete namespace predictive-demo` removes only this demo's Kubernetes resources. The local Docker image remains.
