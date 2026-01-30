# uR2NULL Deployment Guide

## Quick Start

### 1. Run Everything Locally (Easiest)

```bash
# One command - demo mode
python demo-server.py

# Open: http://localhost:3000
```

### 2. Run Production GENIUS Backend

```bash
cd visit/GENIUS

# Install dependencies
pip install -r requirements.txt

# Run server
python main.py

# Server runs on: http://localhost:8000
```

### 3. Serve trapbox

```bash
cd visit/trapbox

# Any web server works:
python -m http.server 8080

# Or use nginx, Apache, Caddy, etc.
```

## Production Deployment

### trapbox (Frontend)

**Requirements:** Any static file server

**Options:**
- Nginx
- Apache
- Caddy
- Vercel
- Netlify
- GitHub Pages
- Cloudflare Pages

**Configuration:**
Update `GENIUS_ENDPOINT` in `collector.js` to point to your GENIUS server:

```javascript
const GENIUS_ENDPOINT = 'https://genius.yourdomain.com/api/genius/infer';
```

### GENIUS (Backend)

**Requirements:**
- Python 3.9+
- 512MB RAM minimum (2GB+ recommended)
- GeoIP databases (optional but recommended)

**Setup:**

```bash
cd visit/GENIUS

# Install dependencies
pip install -r requirements.txt

# Download GeoIP databases (optional)
# Sign up at: https://dev.maxmind.com/geoip/geolite2-free-geolocation-data
# Download GeoLite2-City.mmdb and GeoLite2-ASN.mmdb
# Place in: baselines/data/

# Run with gunicorn (production)
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000

# Or with uvicorn (development)
python main.py
```

**Environment Variables:**

```bash
# Optional
GEOIP_DB_PATH=/path/to/geoip/databases
LOG_LEVEL=INFO
```

**Nginx Reverse Proxy:**

```nginx
server {
    listen 80;
    server_name genius.yourdomain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## Architecture

```
┌─────────────────┐
│   trapbox/      │  Static files (HTML, JS)
│   index.html    │  Served by any web server
└────────┬────────┘
         │ POST /api/genius/infer
         ▼
┌─────────────────┐
│   GENIUS/       │  FastAPI Python server
│   main.py       │  Runs on port 8000
└─────────────────┘
```

## Performance

- **trapbox**: Instant (static files)
- **GENIUS**: 50-200ms per inference (depends on signal count)
- **Scalability**: Horizontal scaling via load balancer

## Security

### trapbox
- Served over HTTPS in production
- No sensitive data stored
- All collection is transparent

### GENIUS
- Rate limiting recommended
- CORS configured for your trapbox domain
- No PII stored
- IP addresses hashed in metrics
- Logs rotated automatically

## Monitoring

### Health Check

```bash
curl http://localhost:8000/health
```

### Metrics

```bash
curl http://localhost:8000/api/genius/stats
```

### Logs

```bash
tail -f visit/GENIUS/logs/genius.log
```

## Troubleshooting

### trapbox shows "GENIUS Unavailable"

1. Check GENIUS is running: `curl http://localhost:8000/health`
2. Check CORS settings in `main.py`
3. Check `GENIUS_ENDPOINT` in `collector.js`
4. Check browser console for errors

### GENIUS returns 500 errors

1. Check logs: `visit/GENIUS/logs/genius.log`
2. Verify dependencies: `pip install -r requirements.txt`
3. Check Python version: `python --version` (needs 3.9+)

### Slow inference times

1. Check signal count (>200 signals may be slow)
2. Add more gunicorn workers
3. Enable Redis caching (future feature)
4. Check GeoIP database performance

## Scaling

### Horizontal Scaling

```
                    ┌─> GENIUS Instance 1
Load Balancer ──────┼─> GENIUS Instance 2
                    └─> GENIUS Instance 3
```

### Database (Future)

For production baselines and historical data:
- PostgreSQL for structured data
- Redis for caching
- TimescaleDB for time-series metrics

## Cost Estimates

### Small Scale (< 1000 requests/day)
- **trapbox**: $0 (static hosting)
- **GENIUS**: $5-10/month (VPS)
- **Total**: ~$10/month

### Medium Scale (< 100K requests/day)
- **trapbox**: $0 (CDN)
- **GENIUS**: $20-50/month (better VPS)
- **Total**: ~$50/month

### Large Scale (> 1M requests/day)
- **trapbox**: $0-20/month (CDN with high traffic)
- **GENIUS**: $100-500/month (multiple instances + load balancer)
- **Database**: $50-200/month
- **Total**: ~$500/month

## License

*(To be determined)*
