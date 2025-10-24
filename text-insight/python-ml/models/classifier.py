"""
Text Classification Models

This module provides text classification for:
- Sentiment Analysis (Positive/Negative/Neutral)
- Spam Detection (Spam/Not Spam)
- Toxicity Detection (Toxic/Safe)

Models are trained on synthetic/sample data for demonstration purposes.
In production, you'd train on real labeled datasets.
"""

import logging
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

logger = logging.getLogger(__name__)


class TextClassifier:
    """
    Text classification using scikit-learn models
    
    Uses TF-IDF vectorization + Logistic Regression for:
    - Sentiment analysis
    - Spam detection
    - Toxicity detection
    """
    
    def __init__(self):
        """Initialize and train all classifiers"""
        self.sentiment_model = None
        self.spam_model = None
        self.toxicity_model = None
        
        self._train_models()
    
    def _train_models(self):
        """Train all classification models with sample data"""
        logger.info("Training sentiment analysis model...")
        self._train_sentiment_model()
        
        logger.info("Training spam detection model...")
        self._train_spam_model()
        
        logger.info("Training toxicity detection model...")
        self._train_toxicity_model()
        
        logger.info("All models trained successfully!")
    
    def _train_sentiment_model(self):
        """Train sentiment analysis model"""
        # Sample training data (in production, use real datasets)
        training_data = [
            # Positive
            ("I love this product!", "POSITIVE"),
            ("This is amazing and wonderful", "POSITIVE"),
            ("Excellent quality and service", "POSITIVE"),
            ("Best purchase ever", "POSITIVE"),
            ("Highly recommend this", "POSITIVE"),
            ("Fantastic experience", "POSITIVE"),
            ("So happy with this", "POSITIVE"),
            ("Great value for money", "POSITIVE"),
            # Negative
            ("I hate this", "NEGATIVE"),
            ("Terrible quality", "NEGATIVE"),
            ("Waste of money", "NEGATIVE"),
            ("Very disappointed", "NEGATIVE"),
            ("Worst product ever", "NEGATIVE"),
            ("Don't buy this", "NEGATIVE"),
            ("Awful experience", "NEGATIVE"),
            ("Complete garbage", "NEGATIVE"),
            # Neutral
            ("It's okay", "NEUTRAL"),
            ("Average product", "NEUTRAL"),
            ("Nothing special", "NEUTRAL"),
            ("Standard quality", "NEUTRAL"),
            ("It works as expected", "NEUTRAL"),
            ("Decent but not great", "NEUTRAL"),
            ("Fair for the price", "NEUTRAL"),
            ("Mediocre at best", "NEUTRAL"),
        ]
        
        texts, labels = zip(*training_data)
        
        # Create pipeline: TF-IDF + Logistic Regression
        self.sentiment_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.sentiment_model.fit(texts, labels)
    
    def _train_spam_model(self):
        """Train spam detection model"""
        training_data = [
            # Spam
            ("CLICK HERE TO WIN $1000000!!!", "SPAM"),
            ("Congratulations! You've won a free iPhone!", "SPAM"),
            ("Make money fast working from home", "SPAM"),
            ("Limited time offer! Act now!", "SPAM"),
            ("FREE GIFT CARD CLAIM NOW", "SPAM"),
            ("You have been selected for a prize", "SPAM"),
            ("Lose weight fast with this trick", "SPAM"),
            ("Hot singles in your area", "SPAM"),
            # Not Spam
            ("Meeting scheduled for tomorrow at 2pm", "NOT_SPAM"),
            ("Your order has been shipped", "NOT_SPAM"),
            ("Thanks for your email, I'll review it", "NOT_SPAM"),
            ("Here's the document you requested", "NOT_SPAM"),
            ("Can we schedule a call next week?", "NOT_SPAM"),
            ("Please find the report attached", "NOT_SPAM"),
            ("Looking forward to our meeting", "NOT_SPAM"),
            ("Thank you for your purchase", "NOT_SPAM"),
        ]
        
        texts, labels = zip(*training_data)
        
        self.spam_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.spam_model.fit(texts, labels)
    
    def _train_toxicity_model(self):
        """Train toxicity detection model"""
        training_data = [
            # Toxic
            ("You are an idiot", "TOXIC"),
            ("Shut up stupid", "TOXIC"),
            ("Go to hell", "TOXIC"),
            ("You're worthless", "TOXIC"),
            ("I hate you so much", "TOXIC"),
            ("You're the worst", "TOXIC"),
            ("Die in a fire", "TOXIC"),
            ("Nobody likes you", "TOXIC"),
            # Safe
            ("I disagree with your opinion", "SAFE"),
            ("That's not quite right", "SAFE"),
            ("I have a different perspective", "SAFE"),
            ("Let me explain my view", "SAFE"),
            ("I think you're mistaken", "SAFE"),
            ("That's interesting", "SAFE"),
            ("Good point", "SAFE"),
            ("Thank you for sharing", "SAFE"),
        ]
        
        texts, labels = zip(*training_data)
        
        self.toxicity_model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('clf', LogisticRegression(random_state=42, max_iter=1000))
        ])
        
        self.toxicity_model.fit(texts, labels)
    
    def predict_sentiment(self, text: str) -> dict:
        """
        Predict sentiment of text
        
        Args:
            text: Input text to classify
            
        Returns:
            dict with label, confidence, and scores for all classes
        """
        if not self.sentiment_model:
            raise Exception("Sentiment model not loaded")
        
        # Get prediction probabilities
        proba = self.sentiment_model.predict_proba([text])[0]
        classes = self.sentiment_model.classes_
        
        # Get predicted label and confidence
        pred_idx = np.argmax(proba)
        label = classes[pred_idx]
        confidence = float(proba[pred_idx])
        
        # Create scores dict for all classes
        scores = {cls: float(prob) for cls, prob in zip(classes, proba)}
        
        return {
            'label': label,
            'confidence': confidence,
            'scores': scores
        }
    
    def predict_spam(self, text: str) -> dict:
        """
        Detect spam in text
        
        Args:
            text: Input text to classify
            
        Returns:
            dict with label and confidence
        """
        if not self.spam_model:
            raise Exception("Spam model not loaded")
        
        proba = self.spam_model.predict_proba([text])[0]
        classes = self.spam_model.classes_
        
        pred_idx = np.argmax(proba)
        label = classes[pred_idx]
        confidence = float(proba[pred_idx])
        
        return {
            'label': label,
            'confidence': confidence
        }
    
    def predict_toxicity(self, text: str) -> dict:
        """
        Detect toxicity in text
        
        Args:
            text: Input text to classify
            
        Returns:
            dict with label and confidence
        """
        if not self.toxicity_model:
            raise Exception("Toxicity model not loaded")
        
        proba = self.toxicity_model.predict_proba([text])[0]
        classes = self.toxicity_model.classes_
        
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
            self.sentiment_model is not None,
            self.spam_model is not None,
            self.toxicity_model is not None
        ])

