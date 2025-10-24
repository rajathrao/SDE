#!/usr/bin/env python3
"""
API Security Scanner - ML Service

🎓 LEARNING FLASK BASICS:
1. Flask is a "micro" web framework - minimal, explicit, easy to understand
2. Routes (@app.route) map URLs to Python functions
3. Request/Response handling with jsonify
4. CORS for cross-origin requests (React → Flask)

🎓 WHY FLASK FOR ML?
- Lightweight: No overhead, just serve predictions
- Simple: Easy to deploy, debug, and understand
- Standard: Most ML models use Flask/FastAPI in production
- Your datascience team likely uses this pattern!

Architecture:
Flask App → Load Models (startup) → Serve Predictions (REST API)
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import time
from models.classifier import APISecurityClassifier

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
# 🎓 LEARNING: Flask(__name__) creates the web application
app = Flask(__name__)

# Enable CORS so React frontend can call this API
# 🎓 LEARNING: Without CORS, browser blocks cross-origin requests
CORS(app)

# Initialize ML models
# 🎓 LEARNING: Models load ONCE on startup, then serve predictions fast
logger.info("Loading ML models...")
classifier = APISecurityClassifier()
logger.info("ML models loaded successfully!")


@app.route('/health', methods=['GET'])
def health():
    """
    Health check endpoint
    
    🎓 LEARNING: Health checks are crucial for:
    - Kubernetes liveness/readiness probes
    - Load balancer health monitoring
    - Deployment verification
    """
    return jsonify({
        'status': 'healthy',
        'service': 'api-security-ml',
        'models_loaded': classifier.is_ready()
    }), 200


@app.route('/models/info', methods=['GET'])
def models_info():
    """
    Get information about loaded models
    
    🎓 LEARNING: Observability - expose what models are running
    Helps with debugging and monitoring in production
    """
    return jsonify({
        'models': {
            'sensitive_data': {
                'type': 'Hybrid (Regex + TfidfVectorizer + LogisticRegression)',
                'detects': ['Credit Card', 'SSN', 'Email', 'Phone', 'API Keys', 'JWT', 'AWS Keys'],
                'method': 'Fast regex first, then ML for uncertain cases',
                'ready': classifier.is_ready()
            },
            'shadow_api': {
                'type': 'TfidfVectorizer + LogisticRegression',
                'detects': ['Undocumented endpoints', 'Internal/debug paths'],
                'classes': ['SHADOW', 'PUBLISHED'],
                'ready': classifier.is_ready()
            },
            'risk_level': {
                'type': 'TfidfVectorizer + LogisticRegression',
                'detects': ['Security risk level of API requests'],
                'classes': ['HIGH', 'MEDIUM', 'LOW'],
                'ready': classifier.is_ready()
            },
            'exposure_type': {
                'type': 'TfidfVectorizer + LogisticRegression',
                'detects': ['API exposure level'],
                'classes': ['INTERNAL', 'EXTERNAL', 'PUBLIC'],
                'ready': classifier.is_ready()
            }
        },
        'production_inspiration': 'Based on production analysis: 4,724 shadow APIs detected'
    }), 200


@app.route('/detect/sensitive-data', methods=['POST'])
def detect_sensitive_data():
    """
    Detect sensitive data in text
    
    🎓 LEARNING CONCEPTS:
    1. POST endpoint receives JSON data
    2. Validation: Check required fields exist
    3. Error handling: Return proper HTTP status codes
    4. Timing: Track processing time for monitoring
    
    Example Request:
    POST /detect/sensitive-data
    {
        "text": "My SSN is 123-45-6789 and email is user@example.com"
    }
    
    Example Response:
    {
        "label": "SENSITIVE",
        "confidence": 0.98,
        "method": "REGEX",
        "matches": ["SSN", "EMAIL"],
        "processingTimeMs": 5
    }
    """
    start_time = time.time()
    
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validation: Ensure 'text' field exists
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing "text" field in request body'}), 400
        
        text = data['text']
        
        if not text or not isinstance(text, str):
            return jsonify({'error': 'Text must be a non-empty string'}), 400
        
        # Get prediction from ML model
        result = classifier.detect_sensitive_data(text)
        
        # Add processing time
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Sensitive data detection: {result['label']} ({result['confidence']:.2f}) - {result['method']}")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in sensitive data detection: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/detect/shadow-api', methods=['POST'])
def detect_shadow_api():
    """
    Detect if an API endpoint is a shadow (undocumented) API
    
    🎓 LEARNING: Shadow APIs are security risks!
    - Not documented in OpenAPI specs
    - Often internal/debug endpoints exposed accidentally
    - Can leak sensitive data or allow unauthorized access
    
    Production environment analysis: Found 4,724 shadow APIs!
    
    Example Request:
    {
        "endpoint": "/internal/debug/config"
    }
    
    Example Response:
    {
        "label": "SHADOW",
        "confidence": 0.92,
        "is_shadow": true,
        "processingTimeMs": 8
    }
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'endpoint' not in data:
            return jsonify({'error': 'Missing "endpoint" field in request body'}), 400
        
        endpoint = data['endpoint']
        
        if not endpoint or not isinstance(endpoint, str):
            return jsonify({'error': 'Endpoint must be a non-empty string'}), 400
        
        result = classifier.detect_shadow_api(endpoint)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Shadow API detection: {endpoint} → {result['label']} ({result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in shadow API detection: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/classify/risk-level', methods=['POST'])
def classify_risk_level():
    """
    Classify security risk level of API request
    
    🎓 LEARNING: Risk scoring helps prioritize security issues
    - HIGH: SQL injection, auth bypass, data exposure
    - MEDIUM: Non-conformant requests, unusual patterns
    - LOW: Normal traffic
    
    Example Request:
    {
        "text": "SQL injection attempt: ' OR '1'='1"
    }
    
    Example Response:
    {
        "label": "HIGH",
        "confidence": 0.94,
        "scores": {
            "HIGH": 0.94,
            "MEDIUM": 0.05,
            "LOW": 0.01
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
        
        result = classifier.classify_risk_level(text)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Risk level: {result['label']} ({result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in risk level classification: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/classify/exposure-type', methods=['POST'])
def classify_exposure_type():
    """
    Classify API exposure type
    
    🎓 LEARNING: Understanding API security boundaries
    - INTERNAL: Only accessible from corporate network (10.x.x.x)
    - EXTERNAL: Internet-accessible but requires authentication
    - PUBLIC: Publicly accessible without authentication
    
    Example Request:
    {
        "text": "Internal metrics endpoint 10.241.151.80/metrics"
    }
    
    Example Response:
    {
        "label": "INTERNAL",
        "confidence": 0.89,
        "processingTimeMs": 7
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
        
        result = classifier.classify_exposure_type(text)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Exposure type: {result['label']} ({result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in exposure type classification: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/scan/comprehensive', methods=['POST'])
def comprehensive_scan():
    """
    Run all classifiers on the input
    
    🎓 LEARNING: Composite endpoint for convenience
    Calls all 4 classifiers and returns combined results
    
    Example Request:
    {
        "text": "User SSN 123-45-6789 accessed via /internal/debug/users",
        "endpoint": "/internal/debug/users"
    }
    
    Example Response:
    {
        "sensitive_data": {...},
        "shadow_api": {...},
        "risk_level": {...},
        "exposure_type": {...},
        "processingTimeMs": 35
    }
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Missing request body'}), 400
        
        text = data.get('text', '')
        endpoint = data.get('endpoint', '')
        
        result = {}
        
        # Run all applicable classifiers
        if text:
            result['sensitive_data'] = classifier.detect_sensitive_data(text)
            result['risk_level'] = classifier.classify_risk_level(text)
            result['exposure_type'] = classifier.classify_exposure_type(text)
        
        if endpoint:
            result['shadow_api'] = classifier.detect_shadow_api(endpoint)
        
        processing_time = int((time.time() - start_time) * 1000)
        result['processingTimeMs'] = processing_time
        
        logger.info(f"Comprehensive scan completed in {processing_time}ms")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in comprehensive scan: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


if __name__ == '__main__':
    # Run Flask app
    # 🎓 LEARNING: 
    # - host='0.0.0.0': Listen on all network interfaces (needed for Docker)
    # - port=5000: Standard Flask port
    # - debug=False: Production mode (no auto-reload, better security)
    app.run(host='0.0.0.0', port=5000, debug=False)
