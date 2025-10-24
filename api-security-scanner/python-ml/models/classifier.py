"""
API Security Text Classification Models

🎓 LEARNING GOALS:
- Understand text classification with scikit-learn
- Learn TF-IDF vectorization for feature extraction
- Build real-world API security classifiers
- Train models with synthetic/production data

This module provides classification for:
1. Sensitive Data Detection (PII, credentials, API keys)
2. Shadow API Detection (undocumented endpoints)
3. Risk Level Classification (HIGH/MEDIUM/LOW)
4. API Exposure Type (INTERNAL/EXTERNAL/PUBLIC)
"""

import logging
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

logger = logging.getLogger(__name__)


class APISecurityClassifier:
    """
    API Security Text Classification using Machine Learning
    
    🎓 WHAT YOU'LL LEARN:
    - TF-IDF: Term Frequency-Inverse Document Frequency for text vectorization
    - Logistic Regression: Simple but powerful classification algorithm
    - Pipeline: Chain multiple steps (vectorization + classification)
    - Multi-class vs Binary classification
    
    Based on production data analysis (4,724 shadow APIs discovered, resource metrics)
    """
    
    def __init__(self):
        """Initialize and train all classifiers on startup"""
        self.sensitive_data_model = None
        self.shadow_api_model = None
        self.risk_level_model = None
        self.exposure_type_model = None
        
        # Compile regex patterns for sensitive data (fast path)
        self._compile_regex_patterns()
        
        logger.info("Training API security models...")
        self._train_models()
        logger.info("All models trained successfully!")
    
    def _compile_regex_patterns(self):
        """
        Pre-compile regex patterns for fast sensitive data detection
        
        🎓 LEARNING: Regex is faster than ML for known patterns
        Use regex first, then ML for uncertain cases (hybrid approach)
        """
        self.regex_patterns = {
            'CREDIT_CARD': re.compile(r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'),
            'SSN': re.compile(r'\b\d{3}-\d{2}-\d{4}\b'),
            'EMAIL': re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
            'PHONE': re.compile(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'),
            'API_KEY': re.compile(r'\b(sk|pk)_live_[A-Za-z0-9]{24,}\b'),
            'JWT': re.compile(r'\beyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b'),
            'AWS_KEY': re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
        }
    
    def _train_sensitive_data_model(self):
        """
        Train sensitive data detection model
        
        🎓 LEARNING CONCEPTS:
        1. Training Data: Text samples with labels
        2. TfidfVectorizer: Converts text to numerical features
           - max_features=1000: Keep top 1000 most important words
           - ngram_range=(1,2): Use single words and word pairs
        3. LogisticRegression: Binary/multi-class classifier
        """
        # Training data: (text, label)
        # In production, this would come from labeled production data
        training_data = [
            # Sensitive - Credit Cards
            ("Card number 4532-1234-5678-9010 expires 12/25", "SENSITIVE"),
            ("Payment info: 5555-5555-5555-4444", "SENSITIVE"),
            ("Credit card: 4111111111111111", "SENSITIVE"),
            
            # Sensitive - Social Security Numbers
            ("SSN: 123-45-6789 for verification", "SENSITIVE"),
            ("Social security number 987-65-4321", "SENSITIVE"),
            ("Tax ID 555-55-5555", "SENSITIVE"),
            
            # Sensitive - Emails
            ("Contact: john.doe@company.com", "SENSITIVE"),
            ("Email me at user@example.org", "SENSITIVE"),
            
            # Sensitive - API Keys/Tokens
            ("API key: sk_test_EXAMPLE_KEY_NOT_REAL_123", "SENSITIVE"),
            ("Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U", "SENSITIVE"),
            ("AWS key AKIAIOSFODNN7EXAMPLE", "SENSITIVE"),
            
            # Sensitive - Phone Numbers
            ("Call 555-123-4567 for support", "SENSITIVE"),
            ("Phone: 123.456.7890", "SENSITIVE"),
            
            # Not Sensitive - Normal API text
            ("GET /api/users endpoint returns user list", "NOT_SENSITIVE"),
            ("POST request to create new resource", "NOT_SENSITIVE"),
            ("Status code 200 indicates success", "NOT_SENSITIVE"),
            ("Application/json content type", "NOT_SENSITIVE"),
            ("Request parameters include page and limit", "NOT_SENSITIVE"),
            ("Response contains user data", "NOT_SENSITIVE"),
            ("API version 1.0 endpoint", "NOT_SENSITIVE"),
            ("Health check endpoint", "NOT_SENSITIVE"),
        ]
        
        texts, labels = zip(*training_data)
        
        # Create ML pipeline: Text → Numbers → Classification
        self.sensitive_data_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.sensitive_data_model.fit(texts, labels)
    
    def _train_shadow_api_model(self):
        """
        Train shadow API detection model
        
        🎓 LEARNING: Shadow APIs are undocumented endpoints
        From production analysis: 4,724 shadow resources detected!
        
        Indicators:
        - Not in OpenAPI spec
        - No documentation
        - Unusual paths/parameters
        - Internal-only access patterns
        """
        training_data = [
            # Shadow APIs (undocumented, suspicious)
            ("/service/notification_preferences/bulkpreference/{param1}/cellmaxtemperror", "SHADOW"),
            ("/internal/debug/config", "SHADOW"),
            ("/admin/users/export", "SHADOW"),
            ("/api/v2/legacy/backup", "SHADOW"),
            ("/test/users/list", "SHADOW"),
            ("/dev/reset", "SHADOW"),
            ("/service/preferences/{param1}/{param2}/false/false/false/true", "SHADOW"),
            ("/internal/metrics/raw", "SHADOW"),
            
            # Published APIs (documented, expected)
            ("/api/v1/users", "PUBLISHED"),
            ("/api/v1/products/{id}", "PUBLISHED"),
            ("/health", "PUBLISHED"),
            ("/api/auth/login", "PUBLISHED"),
            ("/api/users/{userId}/profile", "PUBLISHED"),
            ("/api/v2/orders", "PUBLISHED"),
            ("/docs/swagger", "PUBLISHED"),
            ("/api/public/status", "PUBLISHED"),
        ]
        
        texts, labels = zip(*training_data)
        
        self.shadow_api_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 3))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.shadow_api_model.fit(texts, labels)
    
    def _train_risk_level_model(self):
        """
        Train risk level classification model
        
        🎓 LEARNING: Multi-class classification (HIGH/MEDIUM/LOW)
        Based on OWASP API Security Top 10 and production risk categories
        """
        training_data = [
            # HIGH RISK
            ("SQL injection attempt: ' OR '1'='1", "HIGH"),
            ("Authentication bypass detected", "HIGH"),
            ("Sensitive data exposed in response", "HIGH"),
            ("Unauthorized access to admin endpoint", "HIGH"),
            ("Rate limit exceeded: 1000 requests per second", "HIGH"),
            ("BOLA attack: accessing other user's data", "HIGH"),
            ("API key leaked in request", "HIGH"),
            
            # MEDIUM RISK
            ("Non-conformant request body structure", "MEDIUM"),
            ("Unusual query parameters detected", "MEDIUM"),
            ("Missing authentication header", "MEDIUM"),
            ("Deprecated API version usage", "MEDIUM"),
            ("Shadow endpoint accessed", "MEDIUM"),
            ("Excessive data returned in response", "MEDIUM"),
            
            # LOW RISK
            ("Normal GET request to public endpoint", "LOW"),
            ("Health check endpoint accessed", "LOW"),
            ("Valid authentication token", "LOW"),
            ("Standard API response", "LOW"),
            ("Conformant request structure", "LOW"),
            ("Public documentation access", "LOW"),
        ]
        
        texts, labels = zip(*training_data)
        
        self.risk_level_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.risk_level_model.fit(texts, labels)
    
    def _train_exposure_type_model(self):
        """
        Train API exposure type classification
        
        🎓 LEARNING: Classify APIs by exposure level
        - INTERNAL: Only accessible from internal network
        - EXTERNAL: Accessible from internet but authenticated
        - PUBLIC: Publicly accessible without auth
        """
        training_data = [
            # INTERNAL
            ("Internal metrics endpoint 10.241.151.80/metrics", "INTERNAL"),
            ("Private admin interface on internal IP", "INTERNAL"),
            ("Database backup endpoint", "INTERNAL"),
            ("Internal service health check", "INTERNAL"),
            ("Configuration management API", "INTERNAL"),
            
            # EXTERNAL (authenticated)
            ("User profile API requires authentication", "EXTERNAL"),
            ("Order management endpoint with API key", "EXTERNAL"),
            ("Payment processing with OAuth", "EXTERNAL"),
            ("Customer data API with JWT token", "EXTERNAL"),
            
            # PUBLIC (no auth required)
            ("Public API documentation", "PUBLIC"),
            ("Health status endpoint", "PUBLIC"),
            ("Public product catalog", "PUBLIC"),
            ("Anonymous rate limit status", "PUBLIC"),
        ]
        
        texts, labels = zip(*training_data)
        
        self.exposure_type_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.exposure_type_model.fit(texts, labels)
    
    def _train_models(self):
        """Train all classification models"""
        self._train_sensitive_data_model()
        self._train_shadow_api_model()
        self._train_risk_level_model()
        self._train_exposure_type_model()
    
    def detect_sensitive_data(self, text: str) -> dict:
        """
        Detect sensitive data in text using hybrid approach
        
        🎓 LEARNING: Two-stage detection
        1. Fast regex matching for known patterns (milliseconds)
        2. ML classification for uncertain cases (10-50ms)
        
        Returns detailed results with:
        - label: SENSITIVE or NOT_SENSITIVE
        - confidence: 0.0 to 1.0
        - matches: List of specific pattern types found
        """
        if not self.sensitive_data_model:
            raise Exception("Sensitive data model not loaded")
        
        # Stage 1: Fast regex detection
        matches = []
        for pattern_name, pattern in self.regex_patterns.items():
            if pattern.search(text):
                matches.append(pattern_name)
        
        # If regex found something, high confidence
        if matches:
            return {
                'label': 'SENSITIVE',
                'confidence': 0.98,
                'method': 'REGEX',
                'matches': matches
            }
        
        # Stage 2: ML classification for uncertain cases
        proba = self.sensitive_data_model.predict_proba([text])[0]
        classes = self.sensitive_data_model.classes_
        
        pred_idx = np.argmax(proba)
        label = classes[pred_idx]
        confidence = float(proba[pred_idx])
        
        return {
            'label': label,
            'confidence': confidence,
            'method': 'ML',
            'matches': []
        }
    
    def detect_shadow_api(self, endpoint: str) -> dict:
        """
        Detect if endpoint is a shadow (undocumented) API
        
        🎓 LEARNING: Pattern recognition in API paths
        Shadow APIs often have:
        - Internal/debug/test in path
        - Unusual parameter counts
        - Non-standard structures
        """
        if not self.shadow_api_model:
            raise Exception("Shadow API model not loaded")
        
        proba = self.shadow_api_model.predict_proba([endpoint])[0]
        classes = self.shadow_api_model.classes_
        
        pred_idx = np.argmax(proba)
        label = classes[pred_idx]
        confidence = float(proba[pred_idx])
        
        return {
            'label': label,
            'confidence': confidence,
            'is_shadow': label == 'SHADOW'
        }
    
    def classify_risk_level(self, text: str) -> dict:
        """
        Classify API security risk level
        
        🎓 LEARNING: Multi-class classification
        Predicts one of: HIGH, MEDIUM, LOW
        Returns probability for each class
        """
        if not self.risk_level_model:
            raise Exception("Risk level model not loaded")
        
        proba = self.risk_level_model.predict_proba([text])[0]
        classes = self.risk_level_model.classes_
        
        pred_idx = np.argmax(proba)
        label = classes[pred_idx]
        confidence = float(proba[pred_idx])
        
        # Create scores dict for all risk levels
        scores = {cls: float(prob) for cls, prob in zip(classes, proba)}
        
        return {
            'label': label,
            'confidence': confidence,
            'scores': scores
        }
    
    def classify_exposure_type(self, text: str) -> dict:
        """
        Classify API exposure type
        
        🎓 LEARNING: Understanding API security boundaries
        - INTERNAL: Should only be accessible from corporate network
        - EXTERNAL: Internet-accessible but requires authentication
        - PUBLIC: Publicly accessible endpoints
        """
        if not self.exposure_type_model:
            raise Exception("Exposure type model not loaded")
        
        proba = self.exposure_type_model.predict_proba([text])[0]
        classes = self.exposure_type_model.classes_
        
        pred_idx = np.argmax(proba)
        label = classes[pred_idx]
        confidence = float(proba[pred_idx])
        
        return {
            'label': label,
            'confidence': confidence
        }
    
    def is_ready(self) -> bool:
        """Check if all models are loaded and ready"""
        return all([
            self.sensitive_data_model is not None,
            self.shadow_api_model is not None,
            self.risk_level_model is not None,
            self.exposure_type_model is not None
        ])
