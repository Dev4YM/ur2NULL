# Quick Start Guide

Get uR2NULL running in minutes.

## Easiest Way (All-in-One Demo)

```bash
python demo-server.py
```

Then open: `http://localhost:3000`

That's it! The demo server serves trapbox and handles GENIUS inference in one process.

---

## Manual Setup

If you want to run trapbox and GENIUS separately:

### What You Need

1. A web server (any will do)
2. Python 3.9+ (for GENIUS)
3. A browser

### Step 1: Serve trapbox

The simplest way to test trapbox:

```bash
cd visit/trapbox
python -m http.server 8080
```

Then open: `http://localhost:8080`

You'll see the page collecting signals, but GENIUS won't be available yet (it will run in demo mode).

## Step 2: Run GENIUS (Optional)

To get real inferences, run the GENIUS server:

```bash
cd visit/GENIUS

# Install dependencies
pip install -r requirements.txt

# Run the server
python api/infer.example.py
```

GENIUS will run on `http://localhost:8000`

## Step 3: Connect them

Update `trapbox/index.html` to point to your GENIUS instance:

```javascript
// Change this line:
const GENIUS_ENDPOINT = '/api/genius/infer';

// To:
const GENIUS_ENDPOINT = 'http://localhost:8000/api/genius/infer';
```

Now reload trapbox and you'll see real inferences!

## Production Deployment

### trapbox
- Just serve `trapbox/index.html` from any web server
- Works with Apache, Nginx, Caddy, Vercel, Netlify, etc.
- No build step needed

### GENIUS
- Deploy as a FastAPI application
- Use gunicorn/uvicorn for production
- Add GeoIP database (MaxMind GeoLite2)
- Configure CORS for your trapbox domain
- Add rate limiting
- Set up baseline database (PostgreSQL recommended)

Example production command:
```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker api.infer:app
```

## Architecture

```
┌─────────────┐
│   Browser   │
└──────┬──────┘
       │ Visit
       ▼
┌─────────────────────┐
│  trapbox/index.html │ ← One HTML file
│  (Collects signals) │
└──────┬──────────────┘
       │ POST /api/genius/infer
       ▼
┌─────────────────────┐
│      GENIUS         │ ← Python server
│  (Infers meaning)   │
└──────┬──────────────┘
       │ JSON response
       ▼
┌─────────────────────┐
│   Display results   │ ← Beautiful UI
└─────────────────────┘
```

## Demo Mode

If GENIUS is unavailable, trapbox automatically switches to demo mode and shows example inferences. This is useful for:
- Testing the UI
- Demonstrating the concept
- Development without running GENIUS

## Next Steps

1. Customize the signals collected in trapbox
2. Add more inference rules to GENIUS
3. Build baseline datasets
4. Deploy to production
5. Iterate based on accuracy

## Troubleshooting

**trapbox shows "GENIUS Unavailable"**
- Check that GENIUS is running
- Check the GENIUS_ENDPOINT URL
- Check CORS settings in GENIUS
- Check browser console for errors

**GENIUS returns empty inferences**
- Check that signals are being sent correctly
- Check GENIUS logs for errors
- Verify inference rules are working

**Signals not collecting**
- Check browser console for JavaScript errors
- Some APIs may not be available in all browsers
- Try a different browser (Chrome/Edge recommended)
