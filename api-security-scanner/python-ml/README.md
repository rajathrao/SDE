# Python ML Service

Flask-based ML service for text classification using scikit-learn.

## Features

- **Sentiment Analysis**: Classify text as Positive/Negative/Neutral
- **Spam Detection**: Detect spam messages
- **Toxicity Detection**: Identify toxic/unsafe content
- **REST API**: Simple Flask endpoints
- **Health Checks**: Built-in health monitoring

## Tech Stack

- Python 3.12
- Flask 3.0
- scikit-learn 1.3.2
- TF-IDF vectorization
- Logistic Regression classifiers

## API Endpoints

### Health & Info
- `GET /health` - Health check
- `GET /models/info` - Model information

### Classification
- `POST /predict/sentiment` - Sentiment analysis
- `POST /predict/spam` - Spam detection
- `POST /predict/toxicity` - Toxicity detection
- `POST /predict/all` - Run all classifiers

## Local Development

### Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the service
python app.py
```

The service will start on `http://localhost:5000`

### Test the API

```bash
# Health check
curl http://localhost:5000/health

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
  -d '{"text": "This is a test message"}'
```

## Docker

```bash
# Build image
docker build -t text-insight-ml:latest .

# Run container
docker run -p 5000:5000 text-insight-ml:latest

# Test
curl http://localhost:5000/health
```

## How It Works

### 1. Text Preprocessing
- Input text is vectorized using TF-IDF (Term Frequency-Inverse Document Frequency)
- Captures both unigrams and bigrams (1-2 word combinations)
- Maximum 1000 features

### 2. Classification
- Uses Logistic Regression for multi-class classification
- Trained on sample data (in production, use real labeled datasets)
- Returns probability scores for each class

### 3. Model Training
- Models are trained on app startup
- Simple synthetic training data for demonstration
- In production, you'd use:
  - Large labeled datasets (e.g., IMDB for sentiment)
  - Regular retraining pipeline
  - Model versioning and A/B testing

## Extending the Models

To add more training data:

1. Edit `models/classifier.py`
2. Add more examples to the training_data lists
3. Restart the service

To use real datasets:
```python
# Example: Using a CSV dataset
import pandas as pd

df = pd.read_csv('sentiment_dataset.csv')
texts = df['text'].tolist()
labels = df['label'].tolist()

self.sentiment_model.fit(texts, labels)
```

## Performance

- Average prediction time: 10-50ms per text
- Can handle concurrent requests
- Models are loaded once at startup
- Stateless service (easy to scale horizontally)

## What You Learn

1. **Flask API Design**: REST endpoints, request handling, error responses
2. **ML Model Serving**: Loading, inference, probability scores
3. **scikit-learn**: TF-IDF, Logistic Regression, pipelines
4. **Text Classification**: Real-world NLP application
5. **API Patterns**: Health checks, versioning, documentation

