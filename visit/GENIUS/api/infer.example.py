"""
GENIUS Inference API - Example Implementation
POST /api/genius/infer

This is a skeleton showing the expected structure.
Actual implementation will be more sophisticated.
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
import time

app = FastAPI(title="GENIUS", description="uR2NULL Inference Engine")

# CORS for trapbox
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


class InferRequest(BaseModel):
    signals: Dict[str, Dict[str, Any]]  # Accept any structure
    
    model_config = {"extra": "allow"}  # Pydantic V2 syntax


class Inference(BaseModel):
    claim: str
    confidence: float
    explanation: str
    evidence: Dict[str, Any]
    category: str


class InferResponse(BaseModel):
    inferences: List[Inference]
    metadata: Dict[str, Any]


@app.post("/api/genius/infer", response_model=InferResponse)
async def infer(request: InferRequest, http_request: Request):
    """
    Main inference endpoint.
    Receives signals from trapbox, returns inferences.
    """
    start_time = time.time()
    
    try:
        signals = request.signals
        client_ip = http_request.client.host
        
        print(f"Received signals from {client_ip}")
        print(f"Signal categories: {list(signals.keys())}")
        
        # Step 1: Enrich with server-side data
        enriched = enrich_signals(signals, client_ip)
        
        # Step 2: Run inference engine
        inferences = run_inference_engine(enriched)
        
        # Step 3: Calculate confidence scores
        inferences = score_confidence(inferences, enriched)
        
        # Step 4: Generate explanations
        inferences = generate_explanations(inferences, enriched)
        
        processing_time = int((time.time() - start_time) * 1000)
        
        print(f"Generated {len(inferences)} inferences in {processing_time}ms")
        
        return InferResponse(
            inferences=inferences,
            metadata={
                "signalsReceived": count_signals(signals),
                "inferencesGenerated": len(inferences),
                "processingTime": processing_time,
                "timestamp": int(time.time() * 1000),
            }
        )
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


def enrich_signals(signals: Dict, client_ip: str) -> Dict:
    """
    Enrich signals with server-side context.
    - IP → GeoIP, ASN
    - Add baselines
    - Add historical context
    """
    # Convert Pydantic models to dicts if needed
    signals_dict = {}
    for category, category_signals in signals.items():
        signals_dict[category] = {}
        for key, signal in category_signals.items():
            # Handle both dict and Pydantic model
            if hasattr(signal, 'model_dump'):
                signals_dict[category][key] = signal.model_dump()
            elif hasattr(signal, 'dict'):
                signals_dict[category][key] = signal.dict()
            else:
                signals_dict[category][key] = signal
    
    enriched = {
        "signals": signals_dict,
        "ip": {
            "address": client_ip,
            "country": "US",  # TODO: GeoIP lookup
            "region": "California",
            "city": "San Francisco",
            "asn": 15169,  # TODO: ASN lookup
            "isp": "Google LLC",
        },
        "baselines": {
            # TODO: Load from database
            "screen_width_p50": 1920,
            "screen_width_p90": 2560,
            "rtt_p50": 50,
            "rtt_p90": 150,
        }
    }
    return enriched


def run_inference_engine(enriched: Dict) -> List[Inference]:
    """
    Main inference logic.
    Apply rules, baselines, and models to generate inferences.
    """
    inferences = []
    signals = enriched["signals"]
    
    # Device class inference
    device_inference = infer_device_class(signals)
    if device_inference:
        inferences.append(device_inference)
    
    # GPU/Graphics inference
    gpu_inference = infer_gpu(signals)
    if gpu_inference:
        inferences.append(gpu_inference)
    
    # Device performance tier
    performance_inference = infer_performance_tier(signals)
    if performance_inference:
        inferences.append(performance_inference)
    
    # Network inference
    network_inference = infer_network_type(signals)
    if network_inference:
        inferences.append(network_inference)
    
    # Privacy inference
    privacy_inference = infer_privacy_level(signals)
    if privacy_inference:
        inferences.append(privacy_inference)
    
    # Operating system
    os_inference = infer_operating_system(signals)
    if os_inference:
        inferences.append(os_inference)
    
    return inferences


def infer_device_class(signals: Dict) -> Optional[Inference]:
    """
    Infer device class (desktop, mobile, tablet).
    """
    device = signals.get("device", {})
    browser = signals.get("browser", {})
    
    screen_width = device.get("screen.width", {}).get("value", 0)
    screen_height = device.get("screen.height", {}).get("value", 0)
    touch_supported = device.get("touch.supported", {}).get("value", False)
    max_touch_points = device.get("hardware.maxTouchPoints", {}).get("value", 0)
    hardware_concurrency = device.get("hardware.concurrency", {}).get("value", 0)
    device_memory = device.get("hardware.deviceMemory", {}).get("value")
    hover_capable = device.get("hover.capable", {}).get("value", True)
    pointer_fine = device.get("pointer.fine", {}).get("value", True)
    
    # Desktop indicators
    desktop_score = 0
    if screen_width >= 1024: desktop_score += 2
    if not touch_supported: desktop_score += 2
    if max_touch_points == 0: desktop_score += 1
    if hardware_concurrency >= 4: desktop_score += 2
    if hover_capable: desktop_score += 1
    if pointer_fine: desktop_score += 1
    if device_memory and device_memory >= 8: desktop_score += 1
    
    # Mobile indicators
    mobile_score = 0
    if screen_width < 768: mobile_score += 3
    if touch_supported: mobile_score += 2
    if max_touch_points > 0: mobile_score += 1
    if not hover_capable: mobile_score += 2
    if not pointer_fine: mobile_score += 2
    if hardware_concurrency <= 8: mobile_score += 1
    
    # Tablet indicators
    tablet_score = 0
    if 768 <= screen_width < 1024: tablet_score += 3
    if touch_supported and screen_width >= 768: tablet_score += 2
    if max_touch_points >= 5: tablet_score += 1
    
    if desktop_score > mobile_score and desktop_score > tablet_score:
        return Inference(
            claim="Desktop Computer",
            confidence=0.0,
            explanation="",
            evidence={
                "screen.width": screen_width,
                "screen.height": screen_height,
                "touch.supported": touch_supported,
                "hardware.concurrency": hardware_concurrency,
                "device_memory": device_memory,
                "hover.capable": hover_capable,
            },
            category="device_class"
        )
    elif mobile_score > desktop_score and mobile_score > tablet_score:
        return Inference(
            claim="Mobile Phone",
            confidence=0.0,
            explanation="",
            evidence={
                "screen.width": screen_width,
                "touch.supported": touch_supported,
                "pointer.fine": pointer_fine,
            },
            category="device_class"
        )
    elif tablet_score > 0:
        return Inference(
            claim="Tablet Device",
            confidence=0.0,
            explanation="",
            evidence={
                "screen.width": screen_width,
                "touch.supported": touch_supported,
                "max_touch_points": max_touch_points,
            },
            category="device_class"
        )
    
    return None


def infer_network_type(signals: Dict) -> Optional[Inference]:
    """
    Infer network type and quality.
    """
    network = signals.get("network", {})
    
    effective_type = network.get("effectiveType", {}).get("value")
    rtt = network.get("rtt", {}).get("value", 0)
    downlink = network.get("downlink", {}).get("value", 0)
    
    if effective_type == "4g" or (rtt < 100 and downlink > 5):
        return Inference(
            claim="High-Speed Connection",
            confidence=0.0,
            explanation="",
            evidence={
                "effectiveType": effective_type,
                "rtt": rtt,
                "downlink": downlink,
            },
            category="network_quality"
        )
    
    return None


def infer_gpu(signals: Dict) -> Optional[Inference]:
    """
    Infer GPU/graphics card information.
    """
    browser = signals.get("browser", {})
    
    webgl_renderer = browser.get("webgl.renderer", {}).get("value")
    webgl_vendor = browser.get("webgl.vendor", {}).get("value")
    
    if webgl_renderer:
        # Parse GPU info
        gpu_info = f"{webgl_vendor} - {webgl_renderer}" if webgl_vendor else webgl_renderer
        
        # Determine GPU tier
        tier = "Unknown"
        if any(x in webgl_renderer.lower() for x in ['rtx 40', 'rtx 30', 'rx 7', 'rx 6']):
            tier = "High-End Gaming GPU"
        elif any(x in webgl_renderer.lower() for x in ['rtx 20', 'gtx 16', 'rx 5', 'radeon pro']):
            tier = "Mid-Range GPU"
        elif any(x in webgl_renderer.lower() for x in ['intel', 'uhd', 'iris']):
            tier = "Integrated Graphics"
        elif any(x in webgl_renderer.lower() for x in ['apple', 'm1', 'm2', 'm3']):
            tier = "Apple Silicon GPU"
        
        return Inference(
            claim=f"Graphics Card: {gpu_info}",
            confidence=0.0,
            explanation="",
            evidence={
                "webgl.renderer": webgl_renderer,
                "webgl.vendor": webgl_vendor,
                "tier": tier,
            },
            category="hardware_gpu"
        )
    
    return None


def infer_performance_tier(signals: Dict) -> Optional[Inference]:
    """
    Infer overall device performance tier.
    """
    device = signals.get("device", {})
    performance = signals.get("performance", {})
    browser = signals.get("browser", {})
    
    cores = device.get("hardware.concurrency", {}).get("value", 0)
    memory = device.get("hardware.deviceMemory", {}).get("value")
    heap_limit = performance.get("memory.jsHeapSizeLimit", {}).get("value", 0)
    webgl_supported = browser.get("webgl.supported", {}).get("value", False)
    webgl2_supported = browser.get("webgl2.supported", {}).get("value", False)
    
    # Calculate performance score
    perf_score = 0
    
    if cores >= 16: perf_score += 3
    elif cores >= 8: perf_score += 2
    elif cores >= 4: perf_score += 1
    
    if memory:
        if memory >= 32: perf_score += 4
        elif memory >= 16: perf_score += 3
        elif memory >= 8: perf_score += 2
        elif memory >= 4: perf_score += 1
    
    if heap_limit > 4000000000: perf_score += 2  # > 4GB heap
    elif heap_limit > 2000000000: perf_score += 1  # > 2GB heap
    
    if webgl2_supported: perf_score += 1
    elif webgl_supported: perf_score += 0.5
    
    if perf_score >= 7:
        tier = "High-End Workstation/Gaming PC"
    elif perf_score >= 4:
        tier = "Mid-Range Desktop/Laptop"
    elif perf_score >= 2:
        tier = "Budget/Older Device"
    else:
        tier = "Low-End/Mobile Device"
    
    return Inference(
        claim=f"Performance Tier: {tier}",
        confidence=0.0,
        explanation="",
        evidence={
            "cores": cores,
            "memory_gb": memory,
            "heap_limit_gb": heap_limit / 1000000000 if heap_limit else None,
            "webgl2": webgl2_supported,
            "score": perf_score,
        },
        category="device_performance"
    )


def infer_operating_system(signals: Dict) -> Optional[Inference]:
    """
    Infer operating system from various signals.
    """
    browser = signals.get("browser", {})
    device = signals.get("device", {})
    
    user_agent = browser.get("userAgent", {}).get("value", "")
    platform = device.get("hardware.platform", {}).get("value", "")
    client_platform = browser.get("clientHints.platform", {}).get("value", "")
    
    os_name = "Unknown"
    
    # Use client hints first (most accurate)
    if client_platform:
        os_name = client_platform
    # Fall back to user agent parsing
    elif "Windows NT 10" in user_agent:
        os_name = "Windows 10/11"
    elif "Windows" in user_agent:
        os_name = "Windows"
    elif "Mac OS X" in user_agent or "Macintosh" in user_agent:
        os_name = "macOS"
    elif "Linux" in user_agent and "Android" not in user_agent:
        os_name = "Linux"
    elif "Android" in user_agent:
        os_name = "Android"
    elif "iPhone" in user_agent or "iPad" in user_agent:
        os_name = "iOS/iPadOS"
    
    if os_name != "Unknown":
        return Inference(
            claim=f"Operating System: {os_name}",
            confidence=0.0,
            explanation="",
            evidence={
                "platform": platform,
                "client_platform": client_platform,
                "user_agent_snippet": user_agent[:100],
            },
            category="operating_system"
        )
    
    return None


def infer_privacy_level(signals: Dict) -> Optional[Inference]:
    """
    Infer user privacy consciousness.
    """
    browser = signals.get("browser", {})
    environment = signals.get("environment", {})
    
    dnt = browser.get("doNotTrack", {}).get("value")
    cookie_enabled = browser.get("cookieEnabled", {}).get("value", True)
    local_storage = environment.get("localStorage", {}).get("value", True)
    
    privacy_score = 0
    privacy_indicators = []
    
    if dnt == "1":
        privacy_score += 2
        privacy_indicators.append("Do Not Track enabled")
    
    if not cookie_enabled:
        privacy_score += 2
        privacy_indicators.append("Cookies disabled")
    
    if not local_storage:
        privacy_score += 1
        privacy_indicators.append("LocalStorage blocked")
    
    if privacy_score > 0:
        level = "High" if privacy_score >= 3 else "Moderate"
        return Inference(
            claim=f"{level} Privacy Awareness",
            confidence=0.0,
            explanation="",
            evidence={
                "doNotTrack": dnt,
                "cookieEnabled": cookie_enabled,
                "localStorage": local_storage,
                "indicators": privacy_indicators,
            },
            category="privacy"
        )
    
    return None


def score_confidence(inferences: List[Inference], enriched: Dict) -> List[Inference]:
    """
    Calculate confidence scores for each inference.
    Based on signal quality, baseline strength, correlation.
    """
    for inference in inferences:
        # Simple confidence calculation (TODO: make more sophisticated)
        evidence_count = len(inference.evidence)
        
        # More evidence = higher confidence
        base_confidence = min(0.5 + (evidence_count * 0.1), 0.95)
        
        # Adjust based on category
        if inference.category == "device_class":
            base_confidence *= 1.1  # Device class is usually reliable
        elif inference.category == "privacy":
            base_confidence *= 0.8  # Privacy inferences are less certain
        
        inference.confidence = min(base_confidence, 1.0)
    
    return inferences


def generate_explanations(inferences: List[Inference], enriched: Dict) -> List[Inference]:
    """
    Generate human-readable explanations for each inference.
    """
    for inference in inferences:
        if inference.category == "device_class":
            if "Desktop" in inference.claim:
                parts = []
                if inference.evidence.get('screen.width'):
                    parts.append(f"{inference.evidence['screen.width']}×{inference.evidence.get('screen.height', '?')}px screen")
                if not inference.evidence.get('touch.supported'):
                    parts.append("no touch support")
                if inference.evidence.get('hardware.concurrency'):
                    parts.append(f"{inference.evidence['hardware.concurrency']} CPU cores")
                if inference.evidence.get('device_memory'):
                    parts.append(f"{inference.evidence['device_memory']}GB RAM")
                if inference.evidence.get('hover.capable'):
                    parts.append("mouse/trackpad detected")
                
                inference.explanation = f"Identified as desktop computer based on: {', '.join(parts)}."
            
            elif "Mobile" in inference.claim:
                parts = []
                if inference.evidence.get('screen.width'):
                    parts.append(f"small screen ({inference.evidence['screen.width']}px wide)")
                if inference.evidence.get('touch.supported'):
                    parts.append("touch input")
                if not inference.evidence.get('pointer.fine'):
                    parts.append("coarse pointer (finger)")
                
                inference.explanation = f"Identified as mobile phone based on: {', '.join(parts)}."
            
            elif "Tablet" in inference.claim:
                inference.explanation = (
                    f"Medium screen size ({inference.evidence.get('screen.width')}px) with "
                    f"touch support ({inference.evidence.get('max_touch_points')} touch points) "
                    f"indicates a tablet device."
                )
        
        elif inference.category == "hardware_gpu":
            tier = inference.evidence.get('tier', 'Unknown')
            inference.explanation = (
                f"WebGL reports: {inference.evidence.get('webgl.renderer', 'Unknown')}. "
                f"This is classified as: {tier}. "
                f"Your GPU is visible to all websites through the WebGL API."
            )
        
        elif inference.category == "device_performance":
            score = inference.evidence.get('score', 0)
            cores = inference.evidence.get('cores', 0)
            memory = inference.evidence.get('memory_gb')
            heap = inference.evidence.get('heap_limit_gb')
            
            parts = []
            if cores:
                parts.append(f"{cores} CPU cores")
            if memory:
                parts.append(f"{memory}GB RAM")
            if heap:
                parts.append(f"{heap:.1f}GB JS heap limit")
            
            inference.explanation = (
                f"Performance score: {score}/10. "
                f"Based on: {', '.join(parts)}. "
                f"This indicates a {inference.claim.split(': ')[1].lower()}."
            )
        
        elif inference.category == "operating_system":
            os_name = inference.claim.split(': ')[1]
            inference.explanation = (
                f"Detected {os_name} from user agent string and platform information. "
                f"Platform reported as: {inference.evidence.get('platform', 'unknown')}."
            )
        
        elif inference.category == "network_quality":
            inference.explanation = (
                f"Network quality indicators: RTT {inference.evidence.get('rtt')}ms, "
                f"downlink {inference.evidence.get('downlink')} Mbps, "
                f"effective type: {inference.evidence.get('effectiveType')}."
            )
        
        elif inference.category == "privacy":
            indicators = inference.evidence.get('indicators', [])
            inference.explanation = (
                f"Privacy-conscious behavior detected: {', '.join(indicators)}. "
                f"This suggests awareness of tracking and data collection practices."
            )
    
    return inferences


def count_signals(signals: Dict) -> int:
    """Count total number of signals."""
    count = 0
    for category in signals.values():
        count += len(category)
    return count


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
