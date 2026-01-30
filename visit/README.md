# visit/

Everything happens under **visit/**.

One visit. One page load. One JS execution.

## Structure

- **trapbox/index.html** - Single-page client that collects signals
- **GENIUS/** - Server-side inference engine

## Flow

```
Browser → trapbox (collect) → GENIUS (infer) → Response → Display
```

1. User visits `trapbox/index.html`
2. JavaScript collects legitimate signals (device, browser, network, performance, environment)
3. Signals sent to GENIUS endpoint (`/api/genius/infer`)
4. GENIUS enriches, analyzes, and infers
5. Response returned with inferences + confidence + explanations
6. Results displayed in beautiful UI

## trapbox

**One HTML file. That's it.**

- Collects signals using legitimate browser APIs
- Sends raw signals to GENIUS
- Displays GENIUS response in human-friendly format
- Uses Tailwind CSS for modern UI
- **Never interprets or analyzes** - that's GENIUS's job

## GENIUS

**The brain. All analysis happens here.**

- Receives raw signals from trapbox
- Enriches with server-side data (IP → ASN, GeoIP, etc.)
- Applies statistical inference
- Returns probabilistic claims with confidence scores and explanations

## Signal vs Inference

**Signal** (trapbox domain):
- Raw browser API output
- Timing measurements
- Feature detection results
- No interpretation
- No analysis

**Inference** (GENIUS domain):
- Statistical claims
- Confidence scores
- Baseline comparisons
- Explanations
- All the intelligence

Keep these domains separate. trapbox is dumb. GENIUS is smart.
