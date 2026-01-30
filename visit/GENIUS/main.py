"""
GENIUS - Main Entry Point
Production inference engine for uR2NULL

This is the production server that receives signals from trapbox
and returns statistical inferences with confidence scores.
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
import time
import logging
from contextlib import asynccontextmanager

# Import our modules
from enrichers.ip_enricher import IPEnricher
from enrichers.signal_normalizer import SignalNormalizer
from inference.engine import InferenceEngine
from inference.confidence_scorer import ConfidenceScorer
from utils.logger import setup_logger
from utils.metrics import MetricsCollector

# Setup logging
logger = setup_logger(__name__)

# Initialize components at startup
ip_enricher = None
signal_normalizer = None
inference_engine = None
confidence_scorer = None
metrics_collector = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize components on startup, cleanup on shutdown"""
    global ip_enricher, signal_normalizer, inference_engine, confidence_scorer, metrics_collector
    
    logger.info("Initializing GENIUS components...")
    
    try:
        # Initialize enrichers
        ip_enricher = IPEnricher()
        signal_normalizer = SignalNormalizer()
        
        # Initialize inference engine
        inference_engine = InferenceEngine()
        
        # Initialize confidence scorer
        confidence_scorer = ConfidenceScorer()
        
        # Initialize metrics collector
        metrics_collector = MetricsCollector()
        
        logger.info("GENIUS initialization complete")
        
    except Exception as e:
        logger.error(f"Failed to initialize GENIUS: {e}")
        raise
    
    yield
    
    # Cleanup
    logger.info("Shutting down GENIUS...")
    if metrics_collector:
        metrics_collector.save_metrics()

# Create FastAPI app
app = FastAPI(
    title="GENIUS",
    description="uR2NULL Inference Engine - Statistical inference from browser signals",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your trapbox domain
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Request/Response models
class InferRequest(BaseModel):
    """Request model for inference endpoint"""
    signals: Dict[str, Dict[str, Any]]
    
    model_config = {"extra": "allow"}


class Inference(BaseModel):
    """Single inference result"""
    claim: str
    confidence: float
    explanation: str
    evidence: Dict[str, Any]
    category: str


class InferResponse(BaseModel):
    """Response model for inference endpoint"""
    inferences: List[Inference]
    metadata: Dict[str, Any]


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "GENIUS",
        "version": "1.0.0",
        "status": "operational",
        "description": "uR2NULL Inference Engine"
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "components": {
            "ip_enricher": ip_enricher is not None,
            "signal_normalizer": signal_normalizer is not None,
            "inference_engine": inference_engine is not None,
            "confidence_scorer": confidence_scorer is not None,
        },
        "timestamp": int(time.time() * 1000)
    }


@app.post("/api/genius/infer", response_model=InferResponse)
async def infer(request: InferRequest, http_request: Request):
    """
    Main inference endpoint
    
    Receives signals from trapbox, enriches them with server-side data,
    runs inference engine, calculates confidence scores, and returns
    probabilistic claims with explanations.
    """
    start_time = time.time()
    client_ip = http_request.client.host
    
    try:
        logger.info(f"Inference request from {client_ip}")
        
        # Step 1: Extract and validate signals
        signals = request.signals
        signal_count = sum(len(category) for category in signals.values())
        logger.info(f"Received {signal_count} signals across {len(signals)} categories")
        
        # Step 2: Normalize signals
        logger.debug("Normalizing signals...")
        normalized_signals = signal_normalizer.normalize(signals)
        
        # Step 3: Enrich with server-side data
        logger.debug(f"Enriching signals with IP data for {client_ip}...")
        enriched_data = ip_enricher.enrich(normalized_signals, client_ip)
        
        # Step 4: Run inference engine
        logger.debug("Running inference engine...")
        raw_inferences = inference_engine.infer(enriched_data)
        logger.info(f"Generated {len(raw_inferences)} raw inferences")
        
        # Step 5: Calculate confidence scores
        logger.debug("Calculating confidence scores...")
        scored_inferences = confidence_scorer.score(raw_inferences, enriched_data)
        
        # Step 6: Filter low-confidence inferences
        MIN_CONFIDENCE = 0.3
        filtered_inferences = [
            inf for inf in scored_inferences 
            if inf["confidence"] >= MIN_CONFIDENCE
        ]
        logger.info(f"Filtered to {len(filtered_inferences)} inferences (>= {MIN_CONFIDENCE} confidence)")
        
        # Calculate processing time
        processing_time = int((time.time() - start_time) * 1000)
        
        # Record metrics
        if metrics_collector:
            metrics_collector.record_inference(
                signal_count=signal_count,
                inference_count=len(filtered_inferences),
                processing_time=processing_time,
                client_ip=client_ip
            )
        
        # Build response
        response = InferResponse(
            inferences=filtered_inferences,
            metadata={
                "signalsReceived": signal_count,
                "inferencesGenerated": len(filtered_inferences),
                "processingTime": processing_time,
                "timestamp": int(time.time() * 1000),
                "version": "1.0.0",
                "ipData": enriched_data.get("ip", {})  # Include IP data for UI
            }
        )
        
        logger.info(f"Inference complete in {processing_time}ms")
        return response
        
    except Exception as e:
        logger.error(f"Inference error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Inference failed: {str(e)}")


@app.get("/api/genius/stats")
async def get_stats():
    """Get aggregated statistics"""
    if not metrics_collector:
        return {"error": "Metrics collector not initialized"}
    
    return metrics_collector.get_stats()


if __name__ == "__main__":
    import uvicorn
    
    # Run server
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Disable in production
        log_level="info"
    )
