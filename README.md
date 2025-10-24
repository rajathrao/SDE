# Pet Projects - Learning Microservices

Personal learning projects exploring Kotlin, Python, React, and microservices architecture.

## Projects

### 1. Text Insight (Completed) ✅
**Location:** `text-insight/`

Original learning project for text classification (sentiment, spam, toxicity).

**Tech:** Python + Flask + scikit-learn, Kotlin + Spring Boot, React + Material-UI

### 2. API Security Scanner (In Progress) 🚀
**Location:** `api-security-scanner/`

Real-world API security classifiers based on production data from Enphase.

**Features:**
- **Sensitive Data Detection**: PII, credit cards, SSN, API keys, JWT tokens
- **Shadow API Detection**: Find undocumented endpoints (inspired by 4,724 shadow APIs in prod)
- **Risk Level Classification**: HIGH/MEDIUM/LOW security risk scoring
- **Exposure Type**: INTERNAL/EXTERNAL/PUBLIC API classification

**Tech Stack:**
- **Python ML Service**: Flask + scikit-learn with hybrid regex/ML approach
- **Kotlin API Gateway**: Spring Boot + coroutines for parallel processing
- **React UI**: Material-UI with real-time classification
- **DevOps**: Docker, Kubernetes, docker-compose

**Production Inspiration:**
- Based on real Enphase production data
- 4,724 shadow APIs detected
- Resource metrics and risk scoring patterns
- Real API security patterns from production traffic

## Learning Goals

1. **Python**: Flask, scikit-learn, ML model serving, text classification
2. **Kotlin**: Spring Boot, coroutines, WebFlux, microservices patterns
3. **React**: Hooks, Material-UI, API integration, state management
4. **DevOps**: Docker, Kubernetes, service orchestration, monitoring

## Quick Start

Each project has its own README with detailed setup instructions.

```bash
# API Security Scanner
cd api-security-scanner
docker-compose up --build

# Access at http://localhost:3000
```

## Author

Rajath Rao - Learning by building real-world microservices

## License

MIT - Feel free to learn from and use this code
