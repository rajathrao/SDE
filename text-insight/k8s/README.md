# Kubernetes Deployment

Deploy Text Insight to your Kubernetes cluster.

## Prerequisites

- Kubernetes cluster (AWS EKS, minikube, or any K8s cluster)
- kubectl configured
- Docker images built and available

## Build Images

```bash
# From project root
cd text-insight

# Build Python ML service
docker build -t text-insight-ml:latest ./python-ml

# Build Kotlin API
docker build -t text-insight-api:latest ./kotlin-api

# Build React UI
docker build -t text-insight-ui:latest ./react-ui

# If using remote registry (optional)
docker tag text-insight-ml:latest your-registry/text-insight-ml:latest
docker push your-registry/text-insight-ml:latest
# Repeat for other services
```

## Deploy to Kubernetes

### Deploy All Services

```bash
# Create namespace and deploy everything
kubectl apply -f k8s/

# Check deployment status
kubectl get all -n text-insight

# Watch pods come up
kubectl get pods -n text-insight -w
```

### Deploy Individual Services

```bash
# Create namespace
kubectl apply -f k8s/namespace.yaml

# Deploy Python ML service
kubectl apply -f k8s/python-ml.yaml

# Deploy Kotlin API
kubectl apply -f k8s/kotlin-api.yaml

# Deploy React UI
kubectl apply -f k8s/react-ui.yaml
```

## Access the Application

### Via LoadBalancer (if supported)

```bash
# Get external IP
kubectl get svc react-ui -n text-insight

# Access via browser
http://<EXTERNAL-IP>
```

### Via Port Forward

```bash
# Forward React UI
kubectl port-forward -n text-insight svc/react-ui 3000:80

# Forward Kotlin API (optional, for direct testing)
kubectl port-forward -n text-insight svc/kotlin-api 8080:8080

# Forward Python ML (optional, for direct testing)
kubectl port-forward -n text-insight svc/python-ml 5000:5000

# Access
open http://localhost:3000
```

### Via Ingress (production)

Create an Ingress resource:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: text-insight-ingress
  namespace: text-insight
  annotations:
    kubernetes.io/ingress.class: nginx
spec:
  rules:
  - host: text-insight.yourdomain.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: react-ui
            port:
              number: 80
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: kotlin-api
            port:
              number: 8080
```

## Verify Deployment

```bash
# Check all resources
kubectl get all -n text-insight

# Check pod logs
kubectl logs -n text-insight -l app=python-ml
kubectl logs -n text-insight -l app=kotlin-api
kubectl logs -n text-insight -l app=react-ui

# Describe pods
kubectl describe pod -n text-insight <pod-name>

# Test health endpoints
kubectl exec -n text-insight <kotlin-api-pod> -- curl http://localhost:8080/actuator/health
kubectl exec -n text-insight <python-ml-pod> -- curl http://localhost:5000/health
```

## Scaling

```bash
# Scale Python ML service
kubectl scale deployment python-ml -n text-insight --replicas=3

# Scale Kotlin API
kubectl scale deployment kotlin-api -n text-insight --replicas=3

# Check horizontal pod autoscaling (if configured)
kubectl get hpa -n text-insight
```

## Update Deployment

```bash
# Rebuild image
docker build -t text-insight-api:v2 ./kotlin-api

# Update deployment
kubectl set image deployment/kotlin-api -n text-insight kotlin-api=text-insight-api:v2

# Or apply updated yaml
kubectl apply -f k8s/kotlin-api.yaml

# Rollout status
kubectl rollout status deployment/kotlin-api -n text-insight

# Rollback if needed
kubectl rollout undo deployment/kotlin-api -n text-insight
```

## Monitoring

```bash
# Watch pods
kubectl get pods -n text-insight -w

# View metrics (if metrics-server installed)
kubectl top pods -n text-insight
kubectl top nodes

# Stream logs
kubectl logs -f -n text-insight deployment/kotlin-api
```

## Troubleshooting

### Pods Not Starting

```bash
# Check pod status
kubectl get pods -n text-insight

# Describe pod for events
kubectl describe pod <pod-name> -n text-insight

# Check logs
kubectl logs <pod-name> -n text-insight

# Common issues:
# - Image pull errors: Check imagePullPolicy and image name
# - Resource limits: Adjust requests/limits
# - Liveness probe failing: Increase initialDelaySeconds
```

### Service Not Accessible

```bash
# Check services
kubectl get svc -n text-insight

# Test service from within cluster
kubectl run test --rm -it --image=alpine -- sh
# Inside pod:
apk add curl
curl http://python-ml.text-insight.svc.cluster.local:5000/health
```

### Connectivity Issues

```bash
# Check if pods can reach each other
kubectl exec -n text-insight <kotlin-api-pod> -- curl http://python-ml:5000/health

# Check DNS
kubectl exec -n text-insight <kotlin-api-pod> -- nslookup python-ml
```

## Clean Up

```bash
# Delete all resources
kubectl delete namespace text-insight

# Or delete individually
kubectl delete -f k8s/
```

## Resource Specifications

### Python ML Service
- Replicas: 2
- Memory: 256Mi (request), 512Mi (limit)
- CPU: 250m (request), 500m (limit)
- Port: 5000

### Kotlin API
- Replicas: 2
- Memory: 512Mi (request), 1Gi (limit)
- CPU: 500m (request), 1000m (limit)
- Port: 8080

### React UI
- Replicas: 2
- Memory: 128Mi (request), 256Mi (limit)
- CPU: 100m (request), 200m (limit)
- Port: 80

## Production Considerations

1. **Use Remote Registry**: Push images to ECR, Docker Hub, or private registry
2. **Configure Ingress**: Use nginx-ingress or ALB for production traffic
3. **Add HPA**: Horizontal Pod Autoscaler for dynamic scaling
4. **Configure Secrets**: Use K8s secrets for sensitive config
5. **Add Monitoring**: Prometheus, Grafana, Datadog
6. **Setup Logging**: ELK stack or CloudWatch
7. **Resource Limits**: Tune based on actual usage
8. **Rolling Updates**: Configure strategy for zero-downtime deployments

