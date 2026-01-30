"""
Signal Normalizer
Converts raw signals from trapbox into normalized, comparable format

Handles:
- Type conversion and validation
- Unit normalization (bytes → GB, ms → seconds, etc.)
- Missing value handling
- Outlier detection and flagging
- Signal quality scoring
"""

import logging
from typing import Dict, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class SignalNormalizer:
    """
    Normalizes raw signals from trapbox into standardized format
    """
    
    def __init__(self):
        """Initialize normalizer with validation rules"""
        self.validation_rules = self._load_validation_rules()
    
    def _load_validation_rules(self) -> Dict[str, Dict[str, Any]]:
        """
        Load validation rules for each signal type
        
        Returns rules for range checking, type validation, etc.
        """
        return {
            "screen.width": {
                "type": "number",
                "min": 320,
                "max": 7680,
                "unit": "pixels"
            },
            "screen.height": {
                "type": "number",
                "min": 240,
                "max": 4320,
                "unit": "pixels"
            },
            "hardware.concurrency": {
                "type": "number",
                "min": 1,
                "max": 256,
                "unit": "cores"
            },
            "hardware.deviceMemory": {
                "type": "number",
                "min": 0.25,
                "max": 1024,
                "unit": "GB"
            },
            "network.rtt": {
                "type": "number",
                "min": 0,
                "max": 5000,
                "unit": "ms"
            },
            "network.downlink": {
                "type": "number",
                "min": 0,
                "max": 10000,
                "unit": "Mbps"
            },
        }
    
    def normalize(self, signals: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
        """
        Normalize all signals
        
        Args:
            signals: Raw signals from trapbox
            
        Returns:
            Normalized signals with quality scores
        """
        logger.debug(f"Normalizing {sum(len(cat) for cat in signals.values())} signals")
        
        normalized = {}
        
        for category, category_signals in signals.items():
            normalized[category] = {}
            
            for key, signal_data in category_signals.items():
                # Handle both dict and Pydantic model formats
                if hasattr(signal_data, 'model_dump'):
                    signal_dict = signal_data.model_dump()
                elif hasattr(signal_data, 'dict'):
                    signal_dict = signal_data.dict()
                else:
                    signal_dict = signal_data
                
                # Normalize individual signal
                normalized_signal = self._normalize_signal(
                    category, key, signal_dict
                )
                
                if normalized_signal:
                    normalized[category][key] = normalized_signal
        
        logger.debug(f"Normalized to {sum(len(cat) for cat in normalized.values())} valid signals")
        return normalized
    
    def _normalize_signal(
        self, 
        category: str, 
        key: str, 
        signal: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """
        Normalize a single signal
        
        Args:
            category: Signal category (device, browser, etc.)
            key: Signal key
            signal: Signal data dict
            
        Returns:
            Normalized signal or None if invalid
        """
        value = signal.get("value")
        
        # Skip if no value
        if value is None:
            return None
        
        # Create normalized signal
        normalized = {
            "value": value,
            "type": signal.get("type", type(value).__name__),
            "timestamp": signal.get("timestamp", self._get_timestamp()),
            "metadata": signal.get("metadata", {}),
            "quality": 1.0,  # Default quality score
        }
        
        # Apply validation rules if available
        full_key = f"{key}"
        if full_key in self.validation_rules:
            rules = self.validation_rules[full_key]
            normalized = self._apply_validation(normalized, rules)
        
        # Normalize units
        normalized = self._normalize_units(category, key, normalized)
        
        # Detect outliers
        normalized = self._detect_outliers(category, key, normalized)
        
        return normalized
    
    def _apply_validation(
        self, 
        signal: Dict[str, Any], 
        rules: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Apply validation rules to signal
        
        Checks type, range, and marks invalid signals
        """
        value = signal["value"]
        
        # Type validation
        expected_type = rules.get("type")
        if expected_type == "number" and not isinstance(value, (int, float)):
            signal["quality"] *= 0.5
            signal["metadata"]["validation_warning"] = "Type mismatch"
        
        # Range validation
        if isinstance(value, (int, float)):
            min_val = rules.get("min")
            max_val = rules.get("max")
            
            if min_val is not None and value < min_val:
                signal["quality"] *= 0.3
                signal["metadata"]["validation_warning"] = f"Below minimum ({min_val})"
            
            if max_val is not None and value > max_val:
                signal["quality"] *= 0.3
                signal["metadata"]["validation_warning"] = f"Above maximum ({max_val})"
        
        return signal
    
    def _normalize_units(
        self, 
        category: str, 
        key: str, 
        signal: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Normalize units for easier comparison
        
        Examples:
        - Bytes → GB
        - Milliseconds → Seconds (for some metrics)
        - Add derived metrics
        """
        value = signal["value"]
        
        # Memory: bytes → GB
        if "memory" in key.lower() and "heap" in key.lower():
            if isinstance(value, (int, float)) and value > 1000000:
                signal["normalized_value"] = value / (1024 ** 3)  # bytes to GB
                signal["normalized_unit"] = "GB"
        
        # Large numbers: add human-readable format
        if isinstance(value, (int, float)) and value > 1000000:
            signal["human_readable"] = self._format_large_number(value)
        
        return signal
    
    def _detect_outliers(
        self, 
        category: str, 
        key: str, 
        signal: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Detect statistical outliers
        
        Flags values that are unusually high or low compared to typical ranges
        """
        value = signal["value"]
        
        if not isinstance(value, (int, float)):
            return signal
        
        # Define typical ranges for common signals
        typical_ranges = {
            "screen.width": (1024, 3840),
            "screen.height": (768, 2160),
            "hardware.concurrency": (2, 32),
            "hardware.deviceMemory": (4, 64),
            "network.rtt": (10, 200),
        }
        
        full_key = f"{key}"
        if full_key in typical_ranges:
            min_typical, max_typical = typical_ranges[full_key]
            
            if value < min_typical * 0.5:
                signal["metadata"]["outlier"] = "unusually_low"
                signal["quality"] *= 0.9
            elif value > max_typical * 2:
                signal["metadata"]["outlier"] = "unusually_high"
                signal["quality"] *= 0.9
        
        return signal
    
    def _format_large_number(self, num: float) -> str:
        """Format large numbers in human-readable format"""
        if num >= 1_000_000_000:
            return f"{num / 1_000_000_000:.2f}B"
        elif num >= 1_000_000:
            return f"{num / 1_000_000:.2f}M"
        elif num >= 1_000:
            return f"{num / 1_000:.2f}K"
        else:
            return str(num)
    
    def _get_timestamp(self) -> int:
        """Get current timestamp in milliseconds"""
        import time
        return int(time.time() * 1000)
