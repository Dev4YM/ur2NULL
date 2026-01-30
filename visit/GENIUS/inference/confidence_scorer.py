"""
Confidence Scorer
Calculates confidence scores for inferences based on signal quality and evidence strength
"""

import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class ConfidenceScorer:
    """Calculates confidence scores for inferences"""
    
    def __init__(self):
        """Initialize confidence scorer"""
        self.category_weights = {
            "device_class": 1.0,
            "hardware_gpu": 1.2,  # GPU info is very reliable
            "device_performance": 0.9,
            "operating_system": 1.0,
            "network_quality": 0.8,
            "location": 0.85,  # IP geolocation has some uncertainty
            "privacy": 0.7,
            "vpn_detection": 0.6,  # VPN detection is probabilistic
        }
    
    def score(self, inferences: List[Dict[str, Any]], enriched_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Calculate confidence scores for all inferences
        
        Args:
            inferences: List of inference dicts with confidence=0.0
            enriched_data: Enriched signals for context
            
        Returns:
            Inferences with calculated confidence scores
        """
        logger.debug(f"Scoring {len(inferences)} inferences...")
        
        for inference in inferences:
            base_confidence = self._calculate_base_confidence(inference)
            signal_quality = self._assess_signal_quality(inference, enriched_data)
            category_weight = self.category_weights.get(inference["category"], 1.0)
            
            # Final confidence = base * signal_quality * category_weight
            inference["confidence"] = min(base_confidence * signal_quality * category_weight, 1.0)
            
            logger.debug(f"{inference['claim']}: {inference['confidence']:.2f} confidence")
        
        return inferences
    
    def _calculate_base_confidence(self, inference: Dict[str, Any]) -> float:
        """Calculate base confidence from evidence strength"""
        evidence = inference["evidence"]
        
        # Count non-null evidence items
        evidence_count = sum(1 for v in evidence.values() if v is not None and v != "Unknown")
        
        # More evidence = higher base confidence
        if evidence_count >= 5:
            return 0.95
        elif evidence_count >= 3:
            return 0.85
        elif evidence_count >= 2:
            return 0.75
        else:
            return 0.65
    
    def _assess_signal_quality(self, inference: Dict[str, Any], enriched_data: Dict[str, Any]) -> float:
        """Assess quality of signals used in inference"""
        # In production, would check signal quality scores from normalizer
        # For now, return reasonable default
        return 0.95
