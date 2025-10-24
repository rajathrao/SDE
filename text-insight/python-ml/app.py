#!/usr/bin/env python3
"""
Text Insight ML Service
A Flask-based ML service for text classification
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import time
from models.classifier import TextClassifier

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Initialize ML models
logger.info("Loading ML models...")
classifier = TextClassifier()
logger.info("ML models loaded successfully!")


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'text-insight-ml',
        'models_loaded': classifier.is_ready()
    }), 200


@app.route('/models/info', methods=['GET'])
def models_info():
    """Get information about loaded models"""
    return jsonify({
        'models': {
            'sentiment': {
                'type': 'TfidfVectorizer + LogisticRegression',
                'classes': ['POSITIVE', 'NEGATIVE', 'NEUTRAL'],
                'ready': classifier.is_ready()
            },
            'spam': {
                'type': 'TfidfVectorizer + LogisticRegression',
                'classes': ['SPAM', 'NOT_SPAM'],
                'ready': classifier.is_ready()
            },
            'toxicity': {
                'type': 'TfidfVectorizer + LogisticRegression',
                'classes': ['TOXIC', 'SAFE'],
                'ready': classifier.is_ready()
            }
        }
    }), 200


@app.route('/predict/sentiment', methods=['POST'])
def predict_sentiment():
    """
    Predict sentiment of text
    
    Request Body:
    {
        "text": "I love this product!"
    }
    
    Response:
    {
        "label": "POSITIVE",
        "confidence": 0.95,
        "scores": {
            "POSITIVE": 0.95,
            "NEGATIVE": 0.03,
            "NEUTRAL": 0.02
        },
        "processingTimeMs": 12
    }
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing "text" field in request body'}), 400
        
        text = data['text']
        
        if not text or not isinstance(text, str):
            return jsonify({'error': 'Text must be a non-empty string'}), 400
        
        # Get prediction
        result = classifier.predict_sentiment(text)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Sentiment prediction: {result['label']} (confidence: {result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in sentiment prediction: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/predict/spam', methods=['POST'])
def predict_spam():
    """
    Detect spam in text
    
    Request Body:
    {
        "text": "CLICK HERE TO WIN $1000000!!!"
    }
    
    Response:
    {
        "label": "SPAM",
        "confidence": 0.92,
        "processingTimeMs": 8
    }
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing "text" field in request body'}), 400
        
        text = data['text']
        
        if not text or not isinstance(text, str):
            return jsonify({'error': 'Text must be a non-empty string'}), 400
        
        # Get prediction
        result = classifier.predict_spam(text)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Spam prediction: {result['label']} (confidence: {result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in spam prediction: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/predict/toxicity', methods=['POST'])
def predict_toxicity():
    """
    Detect toxicity in text
    
    Request Body:
    {
        "text": "You are an idiot!"
    }
    
    Response:
    {
        "label": "TOXIC",
        "confidence": 0.88,
        "processingTimeMs": 10
    }
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing "text" field in request body'}), 400
        
        text = data['text']
        
        if not text or not isinstance(text, str):
            return jsonify({'error': 'Text must be a non-empty string'}), 400
        
        # Get prediction
        result = classifier.predict_toxicity(text)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Toxicity prediction: {result['label']} (confidence: {result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in toxicity prediction: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/predict/all', methods=['POST'])
def predict_all():
    """
    Run all classifiers on the text
    
    Request Body:
    {
        "text": "I love this product!"
    }
    
    Response:
    {
        "sentiment": {...},
        "spam": {...},
        "toxicity": {...},
        "processingTimeMs": 35
    }
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing "text" field in request body'}), 400
        
        text = data['text']
        
        if not text or not isinstance(text, str):
            return jsonify({'error': 'Text must be a non-empty string'}), 400
        
        # Get all predictions
        result = {
            'sentiment': classifier.predict_sentiment(text),
            'spam': classifier.predict_spam(text),
            'toxicity': classifier.predict_toxicity(text)
        }
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"All predictions completed in {processing_time}ms")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in combined prediction: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


if __name__ == '__main__':
    # Run Flask app
    app.run(host='0.0.0.0', port=5000, debug=False)

