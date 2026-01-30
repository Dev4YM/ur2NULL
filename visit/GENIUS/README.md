# GENIUS

**The inference engine.** All the intelligence lives here.

## Purpose

GENIUS receives raw signals from trapbox and converts them into **probabilistic inferences** with confidence scores and explanations.

## Core Principles

### Never Claims Certainty
- All outputs are probabilistic
- Every inference has a confidence score (0.0 - 1.0)
- Explanations show the reasoning path

### Statistical, Not Deterministic
- Uses baselines and percentiles
- Compares against historical aggregates
- Applies z-scores and distributions
- No "this user is X" - only "X is likely with confidence Y"

### Explainable
- Every inference includes an explanation
- Evidence is traceable back to signals
- Reasoning is transparent

## Architecture

```
GENIUS/
 ├─ api/
 │   └─ infer.py          # Main endpoint: POST /api/genius/infer
 ├─ enrichers/
 │   ├─ ip.py             # IP → ASN, GeoIP, ISP
 │   ├─ timing.py         # Timing analysis and baselines
 │   └─ device.py         # Device classification
 ├─ inference/
 │   ├─ engine.py         # Main inference orchestrator
 │   ├─ rules.py          # Rule-based inference
 │   └─ models.py         # ML models (future)
 ├─ baselines/
 │   ├─ loader.py         # Load baseline data
 │   └─ data/             # Baseline datasets (percentiles, distributions)
 └─ utils/
     ├─ confidence.py     # Confidence calculation
     └─ explain.py        # Explanation generation
```

## Flow

1. **Receive** signals from trapbox
2. **Enrich** with server-side context (IP → ASN, GeoIP, etc.)
3. **Normalize** signals (convert to comparable units)
4. **Infer** using rules and baselines
5. **Score** confidence for each inference
6. **Explain** reasoning
7. **Return** JSON response

## Input Format

```json
{
  "signals": {
    "device": {
      "screen.width": { "value": 1920, "type": "number", "timestamp": 1234567890 },
      "screen.height": { "value": 1080, "type": "number", "timestamp": 1234567890 }
    },
    "browser": { ... },
    "network": { ... },
    "performance": { ... },
    "environment": { ... }
  }
}
```

## Output Format

```json
{
  "inferences": [
    {
      "claim": "Desktop Device Detected",
      "confidence": 0.92,
      "explanation": "Screen resolution (1920x1080), lack of touch support, and 8 CPU cores suggest a desktop computer.",
      "evidence": {
        "screen.width": 1920,
        "screen.height": 1080,
        "touch.supported": false,
        "hardware.concurrency": 8
      },
      "category": "device_class"
    }
  ],
  "metadata": {
    "signalsReceived": 47,
    "inferencesGenerated": 12,
    "processingTime": 123,
    "timestamp": 1234567890
  }
}
```

## Inference Categories

### Device Class
- Desktop vs Mobile vs Tablet
- Operating system hints
- Hardware tier (low/mid/high-end)

### Network Context
- Connection type (WiFi, Cellular, Ethernet)
- Connection quality (speed, stability)
- Geographic region (from IP)
- ISP/ASN characteristics

### Environment
- Timezone and locale consistency
- Privacy settings (DNT, cookie blocking)
- Browser configuration patterns

### Performance Context
- Device performance tier
- Network performance tier
- Page load characteristics

### Behavioral Patterns
- Bot vs Human likelihood
- Automation detection
- Unusual patterns

## Enrichment Sources

### IP-Based
- **GeoIP**: Country, region, city, coordinates
- **ASN**: Autonomous System Number, ISP name
- **Threat Intel**: Known VPN/proxy/datacenter ranges

### Historical Baselines
- **By ASN**: Typical speeds, RTT, device types
- **By Country**: Common browsers, languages, timezones
- **By Hour**: Traffic patterns, performance metrics
- **By Device Class**: Expected hardware specs

### Real-Time
- **Timing Analysis**: Compare to recent visitors
- **Anomaly Detection**: Flag unusual combinations

## Confidence Scoring

Confidence is calculated based on:

1. **Signal Quality**: How reliable is the source signal?
2. **Baseline Strength**: How much data supports this inference?
3. **Correlation**: Do multiple signals agree?
4. **Contradiction**: Do any signals disagree?
5. **Specificity**: How specific is the claim?

Formula (simplified):
```
confidence = signal_quality * baseline_strength * correlation_factor * (1 - contradiction_penalty)
```

## Example Inferences

### High Confidence (0.8+)
- "Desktop device" (screen size, no touch, high CPU)
- "WiFi connection" (connection type API)
- "Western Europe timezone" (timezone offset + GeoIP)

### Medium Confidence (0.5-0.8)
- "High-end device" (memory, CPU, GPU)
- "Privacy-conscious user" (DNT, limited features)
- "Corporate network" (ASN, timing patterns)

### Low Confidence (0.3-0.5)
- "Gaming PC" (high specs, specific GPU)
- "VPN user" (IP/timezone mismatch)
- "Bot traffic" (timing anomalies)

## Privacy Notes

GENIUS does NOT:
- Store individual user data
- Create persistent identifiers
- Track users across visits
- Attempt to de-anonymize

GENIUS DOES:
- Aggregate statistics for baselines
- Store IP ranges (not individual IPs)
- Log inference accuracy for improvement
- Respect all privacy signals (DNT, etc.)

## Technology Stack

*(To be determined based on implementation preferences)*

Suggested:
- **Language**: Python (FastAPI) or Node.js (Express)
- **Database**: PostgreSQL (baselines) + Redis (cache)
- **GeoIP**: MaxMind GeoLite2
- **ASN**: IPInfo or similar
- **ML** (future): scikit-learn, TensorFlow

## API Endpoint

```
POST /api/genius/infer
Content-Type: application/json

{
  "signals": { ... }
}
```

Response:
```json
{
  "inferences": [ ... ],
  "metadata": { ... }
}
```

## Next Steps

1. Implement basic enrichers (IP → GeoIP, ASN)
2. Create initial rule-based inference engine
3. Build baseline datasets
4. Implement confidence scoring
5. Add explanation generation
6. Deploy and test with trapbox
7. Iterate based on accuracy
