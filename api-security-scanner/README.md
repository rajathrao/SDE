# Text Insight - Real-Time Text Classification

A microservices-based text analysis system with sentiment analysis, spam detection, and toxicity classification.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React UI (Port 3000)                    │
│  - Text input form                                          │
│  - Real-time classification results                         │
│  - Confidence score visualization                           │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP (REST)
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              Kotlin API Gateway (Port 8080)                 │
│  - REST endpoints                                           │
│  - Request validation                                       │
│  - Metrics & monitoring                                     │
│  - Rate limiting                                            │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP
                     ▼
┌─────────────────────────────────────────────────────────────┐
│           Python ML Service (Port 5000)                     │
│  - Sentiment analysis model                                 │
│  - Spam detection model                                     │
│  - Toxicity detection model                                 │
│  - scikit-learn + Flask                                     │
└─────────────────────────────────────────────────────────────┘
```

## Quick Start

### Local Development (Docker Compose)

```bash
# Start all services
docker-compose up

# Access the UI
open http://localhost:3000
```

### Kubernetes Deployment

```bash
# Deploy to your cluster
kubectl apply -f k8s/

# Check status
kubectl get pods -n text-insight
```

## API Endpoints

### Kotlin API (Gateway)
- `POST /api/classify` - Classify text
- `GET /api/stats` - Get usage statistics
- `GET /actuator/health` - Health check

### Python ML Service
- `POST /predict/sentiment` - Sentiment analysis
- `POST /predict/spam` - Spam detection
- `POST /predict/toxicity` - Toxicity detection
- `GET /health` - Health check
- `GET /models/info` - Model information

## Example Request

```bash
curl -X POST http://localhost:8080/api/classify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "I love this product! Amazing quality!",
    "classifiers": ["sentiment", "spam"]
  }'
```

Response:
```json
{
  "text": "I love this product! Amazing quality!",
  "results": {
    "sentiment": {
      "label": "POSITIVE",
      "confidence": 0.95,
      "scores": {
        "POSITIVE": 0.95,
        "NEGATIVE": 0.03,
        "NEUTRAL": 0.02
      }
    },
    "spam": {
      "label": "NOT_SPAM",
      "confidence": 0.88
    }
  },
  "processingTimeMs": 45
}
```

## Project Structure

```
text-insight/
├── kotlin-api/          # Spring Boot API Gateway
│   ├── src/
│   ├── build.gradle.kts
│   └── Dockerfile
├── python-ml/           # Flask ML Service
│   ├── app/
│   ├── models/
│   ├── requirements.txt
│   └── Dockerfile
├── react-ui/            # React Frontend
│   ├── src/
│   ├── package.json
│   └── Dockerfile
├── k8s/                 # Kubernetes manifests
│   ├── namespace.yaml
│   ├── python-ml.yaml
│   ├── kotlin-api.yaml
│   └── react-ui.yaml
└── docker-compose.yml   # Local development
```

## What You'll Learn

### Kotlin (Spring Boot)
- REST API design
- WebClient for HTTP calls
- Request validation
- Error handling
- Metrics with Micrometer
- Kotlin coroutines

### Python (Flask + scikit-learn)
- Flask REST API
- ML model training & serving
- Text preprocessing
- Feature extraction (TF-IDF)
- Model persistence
- API design patterns

### React
- Form handling
- Async API calls
- Real-time updates
- Material-UI components
- Error handling
- Loading states

### DevOps
- Docker multi-stage builds
- docker-compose orchestration
- Kubernetes deployment
- Service discovery
- Health checks
- Resource limits

## Development

Each service has its own README with detailed setup instructions:
- [Kotlin API Setup](kotlin-api/README.md)
- [Python ML Setup](python-ml/README.md)
- [React UI Setup](react-ui/README.md)

