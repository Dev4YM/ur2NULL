# uR2NULL Project Overview

## Current Status: Foundation Complete ✅

The core architecture is in place and ready for development.

## What's Built

### ✅ trapbox (Client)
- **Single HTML file** (`visit/trapbox/index.html`)
- Collects comprehensive browser signals:
  - Device (screen, hardware, touch)
  - Browser (user agent, canvas, WebGL, client hints)
  - Network (connection type, RTT, timing)
  - Performance (navigation, paint, memory)
  - Environment (timezone, locale, privacy settings)
- Beautiful Tailwind UI
- Sends signals to GENIUS
- Displays inferences with confidence scores
- Fallback demo mode if GENIUS unavailable

### ✅ GENIUS (Server)
- **Example implementation** (`visit/GENIUS/api/infer.example.py`)
- FastAPI-based inference engine
- Enrichment framework (IP → GeoIP, ASN)
- Rule-based inference system
- Confidence scoring
- Explanation generation
- Returns structured JSON with inferences

### ✅ Demo Server
- **All-in-one server** (`demo-server.py`)
- Serves trapbox + handles GENIUS in one process
- Perfect for testing and demos
- No configuration needed

### ✅ Documentation
- Main README with philosophy and architecture
- QUICKSTART guide for getting started
- Detailed GENIUS README with inference strategy
- This overview document

## Project Structure

```
uR2NULL/
├── README.md                    # Main project documentation
├── QUICKSTART.md               # Quick start guide
├── PROJECT_OVERVIEW.md         # This file
├── demo-server.py              # All-in-one demo server
├── .gitignore
└── visit/
    ├── README.md               # Visit-level documentation
    ├── trapbox/
    │   └── index.html          # ⭐ Single-page client
    └── GENIUS/
        ├── README.md           # GENIUS documentation
        ├── requirements.txt    # Python dependencies
        └── api/
            └── infer.example.py # ⭐ Example inference engine
```

## How It Works

```
┌─────────────────────────────────────────────────────────────┐
│                         Browser                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ User visits page
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   trapbox/index.html                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 1. Collect signals (device, browser, network, etc.)  │  │
│  │ 2. Send to GENIUS via POST /api/genius/infer        │  │
│  │ 3. Display inferences in beautiful UI                │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ POST { signals: {...} }
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    GENIUS (Server)                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 1. Enrich signals (IP → GeoIP, ASN, baselines)      │  │
│  │ 2. Run inference engine (rules + future ML)         │  │
│  │ 3. Calculate confidence scores                       │  │
│  │ 4. Generate explanations                             │  │
│  │ 5. Return JSON response                              │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ JSON { inferences: [...] }
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Display Results                          │
│  • Inferences with confidence scores                        │
│  • Explanations and evidence                                │
│  • Raw signals (expandable)                                 │
└─────────────────────────────────────────────────────────────┘
```

## Key Design Decisions

### 1. Single HTML File for trapbox ✅
- **Why**: Simplicity, portability, no build step
- **Result**: `trapbox/index.html` is self-contained
- **Benefit**: Deploy anywhere, no dependencies

### 2. trapbox Never Analyzes ✅
- **Why**: Clear separation of concerns
- **Result**: trapbox collects and displays only
- **Benefit**: All intelligence in GENIUS, easier to improve

### 3. Statistical Inferences Only ✅
- **Why**: Ethical, transparent, educational
- **Result**: All outputs are probabilistic with confidence
- **Benefit**: Not tracking, just demonstrating signal surface

### 4. Beautiful UI ✅
- **Why**: Make the concept accessible
- **Result**: Tailwind-based modern interface
- **Benefit**: Users understand what's happening

### 5. Demo Mode Fallback ✅
- **Why**: Work without GENIUS for testing
- **Result**: trapbox shows example inferences if GENIUS unavailable
- **Benefit**: Easy to demo and develop

## What's Next

### Phase 1: Core Functionality
- [ ] Implement full GENIUS enrichment (GeoIP, ASN)
- [ ] Build baseline datasets
- [ ] Add more inference rules
- [ ] Improve confidence scoring
- [ ] Test accuracy and calibration

### Phase 2: Intelligence
- [ ] Historical baseline aggregation
- [ ] Percentile-based analysis
- [ ] Anomaly detection
- [ ] Bot vs human detection
- [ ] Device tier classification

### Phase 3: Scale
- [ ] Database for baselines (PostgreSQL)
- [ ] Caching layer (Redis)
- [ ] Rate limiting
- [ ] Production deployment
- [ ] Monitoring and logging

### Phase 4: ML (Future)
- [ ] Train models on collected data
- [ ] Feature engineering
- [ ] Model serving infrastructure
- [ ] A/B testing framework

## Running the Project

### Quickest Way
```bash
python demo-server.py
# Open http://localhost:3000
```

### Development Mode
```bash
# Terminal 1: trapbox
cd visit/trapbox
python -m http.server 8080

# Terminal 2: GENIUS
cd visit/GENIUS
pip install -r requirements.txt
python api/infer.example.py

# Update trapbox endpoint to http://localhost:8000/api/genius/infer
# Open http://localhost:8080
```

## Philosophy Reminder

uR2NULL exists to demonstrate:

1. **How much is visible** - Legitimate browser APIs expose vast signal surface
2. **How correlation works** - Weak signals combine into strong inferences
3. **How statistics reveal** - Baselines and percentiles expose patterns
4. **How transparency matters** - All collection and inference is documented

This is a **mirror**, not a weapon.

No exploits. No tracking. No dark patterns.

Just showing what's already there.

---

**Status**: Foundation complete, ready for Phase 1 development.

**Next Step**: Implement full GENIUS enrichment and baseline system.
