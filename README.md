# Cloud-Native Microservices Deployment, Monitoring & Terraform IaC

![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-HPA%20%26%20Probes-326CE5?logo=kubernetes&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-AWS%20IaC-7B42BC?logo=terraform&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-VPC%20%7C%20EC2%20%7C%20S3-FF9900?logo=amazonaws&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-Metrics-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Microservice-009688?logo=fastapi&logoColor=white)

## Overview
An end-to-end Cloud & DevOps infrastructure project combining an observable **FastAPI** order-processing microservice, **Kubernetes** orchestration (3 replicas, liveness/readiness probes, `HorizontalPodAutoscaler`), **Prometheus + Grafana** monitoring, **Terraform** AWS infrastructure-as-code, and **GitHub Actions** CI validation.

---

## Cloud-Native DevOps Architecture
![Cloud Microservices Architecture](images/architecture_diagram.png)

---

## Component Breakdown
| Layer | Key Files | Capabilities |
|---|---|---|
| **Microservice** | `app/service.py`, `app/test_service.py`, `Dockerfile` | `/health`, `/api/orders`, Prometheus `/metrics` (`http_requests_total`, `orders_created_total`, latency, uptime) |
| **Kubernetes** | `k8s/configmap.yaml`, `deployment.yaml`, `service.yaml`, `hpa.yaml` | 3 replicas, CPU/Memory limits, `/health` probes, NodePort `30080`, CPU 70% HPA (`3–10` pods) |
| **Observability** | `monitoring/prometheus.yml`, `grafana_dashboard.json`, `docker-compose.yml` | 15s Prometheus scraping + Grafana dashboard for request rate, latency, 5xx errors, uptime |
| **Terraform IaC** | `terraform/main.tf`, `variables.tf`, `outputs.tf` | Custom AWS VPC, public subnet, IGW, Security Group (`22/80/8000`), Docker EC2 host, S3 bucket |
| **CI Validation** | `.github/workflows/devops-ci.yml` | Runs `flake8`, `pytest`, YAML syntax checks, and `terraform validate` |

---

## Setup & Usage

### 1. Run Microservice & Monitoring Stack Locally
```bash
docker compose up --build -d
```
- **Microservice:** `http://localhost:8000/health` and `http://localhost:8000/metrics`
- **Prometheus:** `http://localhost:9090`
- **Grafana:** `http://localhost:3000` (login: `admin` / `admin`)

### 2. Run Unit Tests & Linting
```bash
pip install -r app/requirements.txt
pytest app/test_service.py -v
flake8 app/ --max-line-length=105
```

### 3. Deploy to Kubernetes
```bash
kubectl apply -f k8s/
kubectl get pods,svc,hpa
```

### 4. Provision AWS Infrastructure with Terraform
```bash
cd terraform
terraform init
terraform plan
terraform apply
```
