# Text Insight - Quick Start Guide

Get up and running in 5 minutes! 🚀

## What You Built

A **complete microservices application** with:
- ✅ Python ML service (Flask + scikit-learn)
- ✅ Kotlin API gateway (Spring Boot + coroutines)
- ✅ React UI (Material-UI)
- ✅ Docker containerization
- ✅ Kubernetes deployment manifests

## Option 1: Docker Compose (Easiest)

```bash
cd /Users/rajathrao/workspace/cequence/pet-project/text-insight

# Start all services
docker-compose up --build

# Wait for services to start (~2-3 minutes)
# Then visit: http://localhost:3000
```

That's it! All three services are running:
- React UI: http://localhost:3000
- Kotlin API: http://localhost:8080
- Python ML: http://localhost:5000

### Test It

1. Open http://localhost:3000
2. Type some text: "I love this product!"
3. Click "Classify Text"
4. See real-time results with confidence scores

### Stop Services

```bash
# Stop but keep containers
docker-compose stop

# Stop and remove containers
docker-compose down
```

---

## Option 2: Local Development (Learn Step-by-Step)

Run each service manually to understand how they work.

### Step 1: Python ML Service

```bash
cd python-ml

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run service
python app.py

# Test in new terminal:
curl http://localhost:5000/health
```

### Step 2: Kotlin API

```bash
cd kotlin-api

# Run with Gradle
./gradlew bootRun

# Or build and run jar
./gradlew build
java -jar build/libs/*.jar

# Test in new terminal:
curl http://localhost:8080/api/health
```

### Step 3: React UI

```bash
cd react-ui

# Install dependencies
npm install

# Start dev server
npm start

# Opens automatically at http://localhost:3000
```

---

## Option 3: Kubernetes (Production-like)

Deploy to your local K8s cluster (minikube, Docker Desktop, or AWS EKS).

```bash
cd /Users/rajathrao/workspace/cequence/pet-project/text-insight

# Build images
docker build -t text-insight-ml:latest ./python-ml
docker build -t text-insight-api:latest ./kotlin-api
docker build -t text-insight-ui:latest ./react-ui

# Deploy to Kubernetes
kubectl apply -f k8s/

# Check status
kubectl get pods -n text-insight

# Port forward to access
kubectl port-forward -n text-insight svc/react-ui 3000:80

# Visit http://localhost:3000
```

---

## Test the API Directly

### Python ML Service

```bash
# Sentiment analysis
curl -X POST http://localhost:5000/predict/sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this product!"}'

# Spam detection
curl -X POST http://localhost:5000/predict/spam \
  -H "Content-Type: application/json" \
  -d '{"text": "CLICK HERE TO WIN $1000000!!!"}'

# All classifiers
curl -X POST http://localhost:5000/predict/all \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a test"}'
```

### Kotlin API

```bash
# Classify via gateway
curl -X POST http://localhost:8080/api/classify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "I love this product!",
    "classifiers": ["sentiment", "spam", "toxicity"]
  }'

# Get statistics
curl http://localhost:8080/api/stats

# Health check
curl http://localhost:8080/api/health
```

---

## What Each Service Does

### Python ML Service (Port 5000)
- Trains 3 ML models on startup:
  - Sentiment analysis (Positive/Negative/Neutral)
  - Spam detection (Spam/Not Spam)
  - Toxicity detection (Toxic/Safe)
- Uses TF-IDF vectorization + Logistic Regression
- Simple Flask REST API

**Learn:** Flask, scikit-learn, ML model serving

### Kotlin API (Port 8080)
- Spring Boot gateway
- Validates requests
- Calls Python ML service using WebClient
- Parallel processing with Kotlin coroutines
- Tracks statistics (requests, processing time, uptime)
- Prometheus metrics via Spring Actuator

**Learn:** Spring Boot, Kotlin coroutines, WebFlux, REST APIs

### React UI (Port 3000)
- Material-UI interface
- Text input form
- Real-time classification results
- Confidence score visualizations
- Statistics dashboard
- Example test buttons

**Learn:** React, Material-UI, Axios, state management

---

## Project Structure

```
text-insight/
├── python-ml/              # Flask + scikit-learn ML service
│   ├── app.py             # Main Flask app
│   ├── models/            # ML classifiers
│   ├── requirements.txt
│   └── Dockerfile
│
├── kotlin-api/            # Spring Boot API gateway
│   ├── src/main/kotlin/
│   │   └── com/cequence/pet/textinsight/
│   │       ├── Application.kt
│   │       ├── controller/  # REST endpoints
│   │       ├── service/     # Business logic
│   │       ├── model/       # DTOs
│   │       └── config/      # Configuration
│   ├── build.gradle.kts
│   └── Dockerfile
│
├── react-ui/              # React frontend
│   ├── src/
│   │   ├── App.js         # Main component
│   │   ├── App.css
│   │   └── index.js
│   ├── public/
│   ├── package.json
│   └── Dockerfile
│
├── k8s/                   # Kubernetes manifests
│   ├── namespace.yaml
│   ├── python-ml.yaml
│   ├── kotlin-api.yaml
│   └── react-ui.yaml
│
└── docker-compose.yml     # Local development
```

---

## Learning Path

### Day 1: Python ML Service
- Understand Flask basics
- Learn scikit-learn pipelines
- Explore TF-IDF vectorization
- Practice training/serving models

### Day 2: Kotlin API
- Study Spring Boot setup
- Learn Kotlin coroutines
- Understand WebClient for async calls
- Explore parallel processing patterns

### Day 3: React UI
- Build React components
- Handle async API calls
- Style with Material-UI
- Manage component state

### Day 4: Integration
- Test service-to-service communication
- Debug API calls
- Optimize performance
- Add error handling

### Day 5: Deployment
- Docker containerization
- docker-compose orchestration
- Kubernetes deployment
- Monitor and scale

---

## Common Issues

### Port Already in Use
```bash
# Find process using port
lsof -i :5000
lsof -i :8080
lsof -i :3000

# Kill process
kill -9 <PID>
```

### Docker Build Fails
```bash
# Clean docker cache
docker system prune -a

# Rebuild with no cache
docker-compose build --no-cache
```

### Kotlin API Can't Reach Python
```bash
# Check ML_SERVICE_URL environment variable
echo $ML_SERVICE_URL

# In docker-compose, services use service names:
# ML_SERVICE_URL=http://python-ml:5000

# For local dev, use localhost:
# ML_SERVICE_URL=http://localhost:5000
```

### React Can't Call API
```bash
# Check .env file
cat react-ui/.env

# Should be:
REACT_APP_API_URL=http://localhost:8080

# Restart React dev server after changing .env
```

---

## Next Steps

1. **Improve ML Models**: Add more training data, try different algorithms
2. **Add Features**: User authentication, history, favorites
3. **Enhance UI**: Charts, animations, themes
4. **Scale**: Add caching, load balancing, database
5. **Monitor**: Add logging, metrics, alerting
6. **Deploy**: Push to AWS, GCP, or Azure

---

## Resources

- [Python ML README](python-ml/README.md)
- [Kotlin API README](kotlin-api/README.md)
- [React UI README](react-ui/README.md)
- [Kubernetes README](k8s/README.md)

---

## Need Help?

Check the detailed READMEs in each service directory for more information!

**Happy Learning! 🚀**

