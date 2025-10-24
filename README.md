# Pet Projects - Learning Microservices

Personal learning projects exploring Kotlin, Python, React, and microservices architecture.

## Projects

### 1. Text Insight (Completed) ✅
**Location:** `text-insight/`

Original learning project for text classification (sentiment, spam, toxicity).

**Tech:** Python + Flask + scikit-learn, Kotlin + Spring Boot, React + Material-UI

### 2. API Security Scanner (Active) 🚀
**Location:** `api-security-scanner/`

Real-world API security classifiers based on production data analysis.

**Features:**
- **Sensitive Data Detection**: PII, credit cards, SSN, API keys, JWT tokens
- **Shadow API Detection**: Find undocumented endpoints (4,724+ patterns from prod)
- **Risk Level Classification**: HIGH/MEDIUM/LOW security risk scoring
- **Attack Type Detection**: SQLi, XSS, BOLA/IDOR patterns
- **Exposure Type**: INTERNAL/EXTERNAL/PUBLIC API classification

**Tech Stack:**
- **Python ML Service**: Flask + scikit-learn (hybrid regex/ML approach)
- **Kotlin API Gateway**: Spring Boot + WebFlux + coroutines
- **React UI**: Material-UI with real-time classification
- **DevOps**: Docker, Kubernetes, docker-compose

## Quick Start

### Running Locally

```bash
cd api-security-scanner
docker-compose up -d

# Test the ML service
curl http://localhost:5001/health
```

### Example API Calls

```bash
# Detect sensitive data
curl -X POST http://localhost:5001/detect/sensitive-data \
  -H "Content-Type: application/json" \
  -d '{"text": "My SSN is 123-45-6789 and email is john@example.com"}'

# Detect shadow APIs
curl -X POST http://localhost:5001/detect/shadow-api \
  -H "Content-Type: application/json" \
  -d '{"endpoint": "/internal/debug/config"}'

# Classify risk level
curl -X POST http://localhost:5001/classify/risk-level \
  -H "Content-Type: application/json" \
  -d '{"text": "SQL injection: OR 1=1"}'

# Detect attack type
curl -X POST http://localhost:5001/detect/attack-type \
  -H "Content-Type: application/json" \
  -d '{"text": "<script>alert(1)</script>"}'
```

## Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│  React UI   │─────▶│  Kotlin API  │─────▶│  Python ML  │
│  (port 3000)│      │  (port 8080) │      │  (port 5001)│
└─────────────┘      └──────────────┘      └─────────────┘
```

## Learning Goals

1. **Python**: Flask, scikit-learn, ML model serving, text classification, TF-IDF
2. **Kotlin**: Spring Boot, coroutines, WebFlux, reactive programming
3. **React**: Hooks, Material-UI, API integration, state management
4. **DevOps**: Docker, Kubernetes, service orchestration, monitoring
5. **ML Concepts**: Classification, TF-IDF vectorization, Logistic Regression
6. **API Security**: PII detection, shadow APIs, risk scoring, attack patterns

## Project Structure

```
pet-project/
├── text-insight/              # Completed: Text classification
│   ├── python-ml/            # Flask ML service
│   ├── kotlin-api/           # Spring Boot gateway
│   ├── react-ui/             # React frontend
│   └── docker-compose.yml
│
├── api-security-scanner/      # Active: API security
│   ├── python-ml/            # ML models (sensitive data, shadow API, etc)
│   ├── kotlin-api/           # API orchestration layer
│   ├── react-ui/             # Security dashboard
│   ├── k8s/                  # Kubernetes manifests
│   └── docker-compose.yml
│
└── README.md                 # This file
```

## Production Inspiration

The API Security Scanner is inspired by real production patterns:
- 4,724 shadow API resources detected in production environments
- Real PII/sensitive data detection patterns
- Attack vectors from actual security analysis
- Risk scoring based on production traffic analysis

## Development

### Prerequisites
- Docker & Docker Compose
- Java 17+ (for Kotlin)
- Python 3.12+
- Node.js 18+

### Building from Source

```bash
# Build Python ML service
cd api-security-scanner/python-ml
docker build -t api-security-ml:latest .

# Build Kotlin API (requires Gradle)
cd ../kotlin-api
./gradlew build
docker build -t api-security-api:latest .

# Build React UI
cd ../react-ui
npm install
npm run build
docker build -t api-security-ui:latest .
```

### Kubernetes Deployment

```bash
cd api-security-scanner

# Deploy to your cluster
kubectl apply -f k8s/

# Check status
kubectl get pods -n user-rajath
```

## Testing

The Python ML service includes health checks and model validation:

```bash
# Health check
curl http://localhost:5001/health

# Model info
curl http://localhost:5001/
```

## Author

Rajath Rao - Learning by building real-world microservices

## License

MIT - Feel free to learn from and use this code
