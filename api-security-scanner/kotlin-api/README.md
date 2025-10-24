## Kotlin API Gateway

Spring Boot API that sits between the React UI and Python ML service.

## Features

- **REST API**: Clean endpoints for text classification
- **Request Validation**: Input validation using Jakarta Validation
- **Parallel Processing**: Uses Kotlin coroutines to call ML service
- **Metrics**: Prometheus metrics via Spring Actuator
- **Statistics**: Track usage and performance
- **Health Checks**: Monitor service and ML service health
- **CORS**: Configured for React frontend

## Tech Stack

- Kotlin 1.9.20
- Spring Boot 3.2.0
- Spring WebFlux (for async HTTP calls)
- Kotlin Coroutines
- Micrometer (metrics)
- Jakarta Validation

## API Endpoints

### Classification
```
POST /api/classify
Content-Type: application/json

{
  "text": "I love this product!",
  "classifiers": ["sentiment", "spam", "toxicity"]
}
```

Response:
```json
{
  "text": "I love this product!",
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
    },
    "toxicity": {
      "label": "SAFE",
      "confidence": 0.92
    }
  },
  "processingTimeMs": 45
}
```

### Statistics
```
GET /api/stats
```

Response:
```json
{
  "totalRequests": 152,
  "classificationCounts": {
    "sentiment": 152,
    "spam": 100,
    "toxicity": 85
  },
  "averageProcessingTimeMs": 42.5,
  "uptime": "1h 23m 45s"
}
```

### Health
```
GET /api/health
GET /actuator/health
```

## Local Development

### Prerequisites
- JDK 17+
- Gradle 8.5+ (or use wrapper)

### Run Locally

```bash
# Start the application
./gradlew bootRun

# Or build and run jar
./gradlew build
java -jar build/libs/text-insight-api-1.0.0-SNAPSHOT.jar
```

The service will start on `http://localhost:8080`

### Configuration

Set the ML service URL via environment variable:
```bash
export ML_SERVICE_URL=http://localhost:5000
./gradlew bootRun
```

### Test the API

```bash
# Health check
curl http://localhost:8080/api/health

# Classify text
curl -X POST http://localhost:8080/api/classify \
  -H "Content-Type: application/json" \
  -d '{
    "text": "I love this product!",
    "classifiers": ["sentiment", "spam"]
  }'

# Get stats
curl http://localhost:8080/api/stats

# Prometheus metrics
curl http://localhost:8080/actuator/prometheus
```

## Docker

```bash
# Build image
docker build -t text-insight-api:latest .

# Run container
docker run -p 8080:8080 \
  -e ML_SERVICE_URL=http://python-ml:5000 \
  text-insight-api:latest

# Test
curl http://localhost:8080/api/health
```

## Architecture Highlights

### 1. Async HTTP Calls with WebFlux
```kotlin
suspend fun predictSentiment(text: String): ClassificationResult {
    val response = mlWebClient
        .post()
        .uri("/predict/sentiment")
        .bodyValue(MLRequest(text))
        .awaitExchange { ... }
    ...
}
```

### 2. Parallel Execution with Coroutines
```kotlin
suspend fun classifyText(text: String, classifiers: List<String>) = coroutineScope {
    val jobs = classifiers.map { classifier ->
        async {
            // Each classifier runs in parallel
            when (classifier) {
                "sentiment" -> predictSentiment(text)
                "spam" -> predictSpam(text)
                "toxicity" -> predictToxicity(text)
            }
        }
    }
    // Wait for all to complete
    jobs.awaitAll()
}
```

### 3. Request Validation
```kotlin
data class ClassifyRequest(
    @field:NotBlank(message = "Text cannot be blank")
    @field:Size(min = 1, max = 5000)
    val text: String,
    val classifiers: List<String> = listOf("sentiment", "spam", "toxicity")
)
```

### 4. Statistics Tracking
```kotlin
@Service
class StatsService {
    private val totalRequests = AtomicLong(0)
    private val classificationCounts = ConcurrentHashMap<String, AtomicLong>()
    
    fun recordRequest(classifiers: List<String>, processingTimeMs: Long) {
        totalRequests.incrementAndGet()
        // Track per-classifier counts
    }
}
```

## What You Learn

1. **Spring Boot**: REST API, dependency injection, configuration
2. **Kotlin**: Data classes, coroutines, suspend functions, null safety
3. **WebFlux**: Non-blocking HTTP client for microservice calls
4. **Coroutines**: Parallel async operations, structured concurrency
5. **Validation**: Request validation with Jakarta Bean Validation
6. **Metrics**: Application monitoring with Micrometer/Prometheus
7. **Error Handling**: Exception handling, error responses
8. **Service Architecture**: Gateway pattern, service integration

## Project Structure

```
src/main/kotlin/com/cequence/pet/textinsight/
├── Application.kt              # Main Spring Boot application
├── config/
│   ├── WebClientConfig.kt      # WebClient bean configuration
│   └── CorsConfig.kt           # CORS configuration
├── controller/
│   └── ClassificationController.kt  # REST endpoints
├── service/
│   ├── MLService.kt            # ML service integration
│   └── StatsService.kt         # Statistics tracking
└── model/
    └── Models.kt               # DTOs and data classes
```

## Extending

### Add a new classifier:

1. Add endpoint to MLService:
```kotlin
suspend fun predictNewClassifier(text: String): ClassificationResult {
    // Call Python ML service
}
```

2. Update classifyText method:
```kotlin
when (classifier) {
    "new_classifier" -> "new_classifier" to predictNewClassifier(text)
    ...
}
```

3. That's it! The controller and stats service automatically handle it.

