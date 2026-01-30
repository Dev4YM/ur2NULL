"""
Metrics Collector
Tracks inference statistics and performance metrics
"""

import logging
from typing import Dict, Any
from collections import defaultdict
import json
from pathlib import Path
import time

logger = logging.getLogger(__name__)

class MetricsCollector:
    """Collects and stores metrics about inference operations"""
    
    def __init__(self):
        """Initialize metrics collector"""
        self.metrics = {
            "total_requests": 0,
            "total_signals": 0,
            "total_inferences": 0,
            "avg_processing_time": 0.0,
            "requests_by_ip": defaultdict(int),
            "inferences_by_category": defaultdict(int),
        }
        self.start_time = time.time()
    
    def record_inference(
        self, 
        signal_count: int, 
        inference_count: int, 
        processing_time: int,
        client_ip: str
    ):
        """Record metrics from an inference request"""
        self.metrics["total_requests"] += 1
        self.metrics["total_signals"] += signal_count
        self.metrics["total_inferences"] += inference_count
        
        # Update average processing time
        n = self.metrics["total_requests"]
        old_avg = self.metrics["avg_processing_time"]
        self.metrics["avg_processing_time"] = (old_avg * (n - 1) + processing_time) / n
        
        # Track by IP (anonymized)
        ip_hash = hash(client_ip) % 10000
        self.metrics["requests_by_ip"][ip_hash] += 1
    
    def get_stats(self) -> Dict[str, Any]:
        """Get current statistics"""
        uptime = time.time() - self.start_time
        
        return {
            "uptime_seconds": int(uptime),
            "total_requests": self.metrics["total_requests"],
            "total_signals_processed": self.metrics["total_signals"],
            "total_inferences_generated": self.metrics["total_inferences"],
            "avg_processing_time_ms": round(self.metrics["avg_processing_time"], 2),
            "unique_clients": len(self.metrics["requests_by_ip"]),
        }
    
    def save_metrics(self):
        """Save metrics to file"""
        metrics_dir = Path("metrics")
        metrics_dir.mkdir(exist_ok=True)
        
        filepath = metrics_dir / f"metrics_{int(time.time())}.json"
        
        with open(filepath, 'w') as f:
            json.dump(self.get_stats(), f, indent=2)
        
        logger.info(f"Metrics saved to {filepath}")
