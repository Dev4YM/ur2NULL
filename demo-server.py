#!/usr/bin/env python3
"""
uR2NULL Demo Server

Serves trapbox HTML and handles GENIUS inference in one simple server.
Perfect for testing and demos.

Usage:
    python demo-server.py

Then open: http://localhost:3000
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import os
from urllib.parse import urlparse

class uR2NULLHandler(SimpleHTTPRequestHandler):
    """
    Custom handler that:
    - Serves trapbox/index.html from /
    - Handles GENIUS inference at /api/genius/infer
    """
    
    def do_GET(self):
        """Serve trapbox HTML"""
        if self.path == '/' or self.path == '/index.html':
            self.path = '/visit/trapbox/index.html'
        return SimpleHTTPRequestHandler.do_GET(self)
    
    def do_POST(self):
        """Handle GENIUS inference"""
        if self.path == '/api/genius/infer':
            self.handle_genius_infer()
        else:
            self.send_error(404, "Not Found")
    
    def handle_genius_infer(self):
        """Process inference request"""
        # Read request body
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        
        try:
            request_data = json.loads(body)
            signals = request_data.get('signals', {})
            
            # Generate inferences
            inferences = self.generate_inferences(signals)
            
            # Build response
            response = {
                'inferences': inferences,
                'metadata': {
                    'signalsReceived': self.count_signals(signals),
                    'inferencesGenerated': len(inferences),
                    'processingTime': 42,
                    'timestamp': 1234567890,
                }
            }
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_error(500, f"Internal Server Error: {str(e)}")
    
    def do_OPTIONS(self):
        """Handle CORS preflight"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def generate_inferences(self, signals):
        """Generate demo inferences based on signals"""
        inferences = []
        
        # Device class inference
        device = signals.get('device', {})
        screen_width = device.get('screen.width', {}).get('value', 0)
        touch_supported = device.get('touch.supported', {}).get('value', False)
        concurrency = device.get('hardware.concurrency', {}).get('value', 0)
        
        if screen_width >= 1024 and not touch_supported:
            inferences.append({
                'claim': 'Desktop Device Detected',
                'confidence': 0.92,
                'explanation': f'Screen resolution ({screen_width}px wide), lack of touch support, and {concurrency} CPU cores suggest a desktop computer.',
                'evidence': {
                    'screen.width': screen_width,
                    'touch.supported': touch_supported,
                    'hardware.concurrency': concurrency,
                },
                'category': 'device_class'
            })
        elif screen_width < 768 and touch_supported:
            inferences.append({
                'claim': 'Mobile Device Detected',
                'confidence': 0.89,
                'explanation': f'Small screen size ({screen_width}px) and touch support indicate a mobile device.',
                'evidence': {
                    'screen.width': screen_width,
                    'touch.supported': touch_supported,
                },
                'category': 'device_class'
            })
        
        # Network inference
        network = signals.get('network', {})
        rtt = network.get('rtt', {}).get('value')
        effective_type = network.get('effectiveType', {}).get('value')
        
        if rtt and rtt < 100:
            inferences.append({
                'claim': 'High-Speed Connection',
                'confidence': 0.85,
                'explanation': f'Low RTT ({rtt}ms) and effective type "{effective_type}" indicate a fast, stable connection.',
                'evidence': {
                    'rtt': rtt,
                    'effectiveType': effective_type,
                },
                'category': 'network_quality'
            })
        
        # Privacy inference
        browser = signals.get('browser', {})
        dnt = browser.get('doNotTrack', {}).get('value')
        
        if dnt == '1':
            inferences.append({
                'claim': 'Privacy-Conscious User',
                'confidence': 0.68,
                'explanation': 'Do Not Track header is enabled, suggesting awareness of privacy settings.',
                'evidence': {
                    'doNotTrack': dnt,
                },
                'category': 'privacy'
            })
        
        # Performance inference
        performance = signals.get('performance', {})
        memory_limit = performance.get('memory.jsHeapSizeLimit', {}).get('value')
        
        if memory_limit and memory_limit > 2000000000:  # > 2GB
            inferences.append({
                'claim': 'High-End Device',
                'confidence': 0.76,
                'explanation': f'Large JS heap size limit ({memory_limit / 1000000000:.1f}GB) and {concurrency} CPU cores suggest a high-end device.',
                'evidence': {
                    'memory.jsHeapSizeLimit': memory_limit,
                    'hardware.concurrency': concurrency,
                },
                'category': 'device_tier'
            })
        
        # Browser inference
        user_agent = browser.get('userAgent', {}).get('value', '')
        if 'Chrome' in user_agent and 'Edg' not in user_agent:
            inferences.append({
                'claim': 'Chrome Browser',
                'confidence': 0.95,
                'explanation': 'User agent string indicates Google Chrome browser.',
                'evidence': {
                    'userAgent': user_agent[:50] + '...',
                },
                'category': 'browser_type'
            })
        elif 'Firefox' in user_agent:
            inferences.append({
                'claim': 'Firefox Browser',
                'confidence': 0.95,
                'explanation': 'User agent string indicates Mozilla Firefox browser.',
                'evidence': {
                    'userAgent': user_agent[:50] + '...',
                },
                'category': 'browser_type'
            })
        
        return inferences
    
    def count_signals(self, signals):
        """Count total signals"""
        count = 0
        for category in signals.values():
            count += len(category)
        return count


def run_server(port=3000):
    """Run the demo server"""
    # Change to project root
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    server_address = ('', port)
    httpd = HTTPServer(server_address, uR2NULLHandler)
    
    print(f"""
╔══════════════════════════════════════════════════════════╗
║                    uR2NULL Demo Server                   ║
╚══════════════════════════════════════════════════════════╝

Server running at: http://localhost:{port}

Open in your browser to see uR2NULL in action!

Press Ctrl+C to stop.
""")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\nShutting down server...")
        httpd.shutdown()


if __name__ == '__main__':
    run_server()
