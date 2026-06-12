import joblib
import os
import numpy as np
from typing import Dict, Tuple
from .schemas import RiskLevel

class MLModelLoader:
    """Load and use the trained ML model for predictions"""
    
    def __init__(self):
        self.model = None
        self.model_path = os.path.join(os.path.dirname(__file__), '..', 'ml_models', 'rockfall_model.joblib')
        self.load_model()
    
    def load_model(self):
        """Load the trained model from disk"""
        try:
            if os.path.exists(self.model_path):
                model_data = joblib.load(self.model_path)
                if isinstance(model_data, dict):
                    self.model = model_data.get('model')
                    self.processor = model_data.get('processor')
                else:
                    self.model = model_data
                print(f"✓ ML Model loaded successfully from {self.model_path}")
            else:
                print(f"⚠ Model file not found at {self.model_path}. Using rule-based fallback.")
        except Exception as e:
            print(f"⚠ Error loading model: {e}. Using rule-based fallback.")
    
    def predict(self, vibration: float, rainfall: float, **kwargs) -> Tuple[RiskLevel, float, float, Dict[str, float]]:
        """
        Make prediction using ML model or fallback to rules
        
        Returns:
            (risk_level, risk_percentage, confidence, factors)
        """
        if self.model is not None:
            try:
                # Use ML model
                features = self._prepare_features(vibration, rainfall, **kwargs)
                prediction = self.model.predict([features])[0]
                probabilities = self.model.predict_proba([features])[0]
                
                risk_percentage = probabilities[1] * 100  # Probability of rockfall
                confidence = max(probabilities)
                
                # Determine risk level
                if risk_percentage >= 80:
                    risk_level = RiskLevel.CRITICAL
                elif risk_percentage >= 60:
                    risk_level = RiskLevel.HIGH
                elif risk_percentage >= 30:
                    risk_level = RiskLevel.MEDIUM
                else:
                    risk_level = RiskLevel.LOW
                
                # Calculate factor contributions (AI Explainability)
                factors = self._calculate_factors(vibration, rainfall, **kwargs)
                
                return risk_level, risk_percentage, confidence, factors
            except Exception as e:
                print(f"Error in ML prediction: {e}. Falling back to rules.")
        
        # Fallback to rule-based prediction
        return self._rule_based_prediction(vibration, rainfall, **kwargs)
    
    def _prepare_features(self, vibration: float, rainfall: float, **kwargs) -> list:
        """Prepare feature vector for ML model"""
        # Map to expected model features
        features = [
            rainfall,  # Rainfall_mm_last_24h
            vibration,  # Vibration_mm_s
            vibration * 0.1,  # Vibration_g (approximation)
            kwargs.get('slope_angle', 35.0),  # Slope_before_deg
            kwargs.get('slope_angle', 35.0),  # Slope_after_deg
            kwargs.get('crack_width', 0.5) * 10,  # Crack_length_before_m
            kwargs.get('crack_width', 0.5) * 10,  # Crack_length_after_m
            kwargs.get('crack_width', 0.5),  # Crack_width_before_cm
            kwargs.get('crack_width', 0.5),  # Crack_width_after_cm
            kwargs.get('groundwater_level', 5.0),  # Groundwater_level_m
            kwargs.get('temperature', 28.0),  # Temperature_C
            kwargs.get('humidity', 65.0),  # Humidity_%
            0.0,  # Wind_speed_m_s
            21.0,  # Latitude (Chhattisgarh)
            82.0,  # Longitude (Chhattisgarh)
        ]
        return features
    
    def _rule_based_prediction(self, vibration: float, rainfall: float, **kwargs) -> Tuple[RiskLevel, float, float, Dict[str, float]]:
        """Fallback rule-based prediction"""
        # Calculate risk score
        risk_score = 0
        factors = {}
        
        # Vibration contribution
        if vibration > 80:
            risk_score += 40
            factors['vibration'] = 40.0
        elif vibration > 60:
            risk_score += 30
            factors['vibration'] = 30.0
        elif vibration > 40:
            risk_score += 15
            factors['vibration'] = 15.0
        else:
            factors['vibration'] = 5.0
            risk_score += 5
        
        # Rainfall contribution
        if rainfall > 50:
            risk_score += 35
            factors['rainfall'] = 35.0
        elif rainfall > 30:
            risk_score += 25
            factors['rainfall'] = 25.0
        elif rainfall > 15:
            risk_score += 15
            factors['rainfall'] = 15.0
        else:
            factors['rainfall'] = 5.0
            risk_score += 5
        
        # Slope angle contribution
        slope = kwargs.get('slope_angle', 0)
        if slope > 45:
            risk_score += 15
            factors['slope_instability'] = 15.0
        elif slope > 35:
            risk_score += 10
            factors['slope_instability'] = 10.0
        else:
            factors['slope_instability'] = 5.0
            risk_score += 5
        
        # Crack width contribution
        crack = kwargs.get('crack_width', 0)
        if crack > 2:
            risk_score += 10
            factors['structural_cracks'] = 10.0
        elif crack > 1:
            risk_score += 5
            factors['structural_cracks'] = 5.0
        else:
            factors['structural_cracks'] = 2.0
        
        # Determine risk level
        if risk_score >= 80:
            risk_level = RiskLevel.CRITICAL
        elif risk_score >= 60:
            risk_level = RiskLevel.HIGH
        elif risk_score >= 30:
            risk_level = RiskLevel.MEDIUM
        else:
            risk_level = RiskLevel.LOW
        
        confidence = 0.75  # Rule-based has lower confidence
        
        return risk_level, float(risk_score), confidence, factors
    
    def _calculate_factors(self, vibration: float, rainfall: float, **kwargs) -> Dict[str, float]:
        """Calculate contribution factors for AI explainability"""
        factors = {
            'vibration': min(vibration / 100 * 40, 40),
            'rainfall': min(rainfall / 50 * 35, 35),
            'slope_instability': min(kwargs.get('slope_angle', 0) / 50 * 15, 15),
            'structural_cracks': min(kwargs.get('crack_width', 0) / 3 * 10, 10),
        }
        return factors


# Singleton instance
ml_model = MLModelLoader()
