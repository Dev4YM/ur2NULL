/**
 * Signal Collector
 * Collects all browser signals without any analysis
 */

// Configuration
const GENIUS_ENDPOINT = 'http://192.168.100.200:8000/api/genius/infer';

// Collected signals storage
let signals = {};
let collectionStartTime = performance.now();

/**
 * Add a signal to the collection
 */
function addSignal(category, key, value, metadata = {}) {
    // Skip undefined/null values
    if (value === undefined || value === null) {
        return;
    }
    
    if (!signals[category]) signals[category] = {};
    signals[category][key] = {
        value: value,
        type: typeof value,
        timestamp: Date.now(),
        metadata: metadata
    };
}

/**
 * Collect all signals
 */
async function collectSignals() {
    updateProgress(10, 'Collecting device signals...');
    collectDevice();
    
    updateProgress(30, 'Collecting browser signals...');
    await collectBrowser();
    
    updateProgress(50, 'Collecting network signals...');
    collectNetwork();
    
    updateProgress(70, 'Collecting performance signals...');
    collectPerformance();
    
    updateProgress(90, 'Collecting environment signals...');
    collectEnvironment();
    
    updateProgress(100, 'Collection complete!');
}

/**
 * Device signals collection
 */
function collectDevice() {
    const s = window.screen;
    
    // Screen properties
    addSignal('device', 'screen.width', s.width);
    addSignal('device', 'screen.height', s.height);
    addSignal('device', 'screen.availWidth', s.availWidth);
    addSignal('device', 'screen.availHeight', s.availHeight);
    addSignal('device', 'screen.colorDepth', s.colorDepth);
    addSignal('device', 'screen.pixelDepth', s.pixelDepth);
    addSignal('device', 'screen.devicePixelRatio', window.devicePixelRatio);
    addSignal('device', 'screen.orientation.type', s.orientation?.type);
    addSignal('device', 'screen.orientation.angle', s.orientation?.angle);
    
    // Physical vs logical pixels
    if (window.devicePixelRatio) {
        addSignal('device', 'screen.physicalWidth', Math.round(s.width * window.devicePixelRatio));
        addSignal('device', 'screen.physicalHeight', Math.round(s.height * window.devicePixelRatio));
    }
    
    // Viewport
    addSignal('device', 'viewport.width', window.innerWidth);
    addSignal('device', 'viewport.height', window.innerHeight);
    addSignal('device', 'viewport.outerWidth', window.outerWidth);
    addSignal('device', 'viewport.outerHeight', window.outerHeight);
    
    // Calculated properties
    const aspectRatio = (s.width / s.height).toFixed(3);
    addSignal('device', 'screen.aspectRatio', parseFloat(aspectRatio));
    addSignal('device', 'screen.totalPixels', s.width * s.height);
    
    // Hardware
    addSignal('device', 'hardware.concurrency', navigator.hardwareConcurrency);
    addSignal('device', 'hardware.deviceMemory', navigator.deviceMemory);
    addSignal('device', 'hardware.platform', navigator.platform);
    addSignal('device', 'hardware.maxTouchPoints', navigator.maxTouchPoints);
    
    // Touch capabilities
    addSignal('device', 'touch.supported', 'ontouchstart' in window);
    
    // Pointer capabilities
    if (window.matchMedia) {
        addSignal('device', 'pointer.fine', window.matchMedia('(pointer: fine)').matches);
        addSignal('device', 'pointer.coarse', window.matchMedia('(pointer: coarse)').matches);
        addSignal('device', 'hover.capable', window.matchMedia('(hover: hover)').matches);
    }
    
    // Battery (async)
    if (navigator.getBattery) {
        navigator.getBattery().then(battery => {
            addSignal('device', 'battery.charging', battery.charging);
            addSignal('device', 'battery.level', Math.round(battery.level * 100));
            addSignal('device', 'battery.chargingTime', battery.chargingTime);
            addSignal('device', 'battery.dischargingTime', battery.dischargingTime);
        }).catch(() => {});
    }
    
    // Media devices (async)
    if (navigator.mediaDevices?.enumerateDevices) {
        navigator.mediaDevices.enumerateDevices().then(devices => {
            const counts = { audioinput: 0, audiooutput: 0, videoinput: 0 };
            devices.forEach(device => {
                if (counts.hasOwnProperty(device.kind)) counts[device.kind]++;
            });
            addSignal('device', 'media.audioInputs', counts.audioinput);
            addSignal('device', 'media.audioOutputs', counts.audiooutput);
            addSignal('device', 'media.videoInputs', counts.videoinput);
        }).catch(() => {});
    }
}

/**
 * Browser signals collection
 */
async function collectBrowser() {
    // Basic identification
    addSignal('browser', 'userAgent', navigator.userAgent);
    addSignal('browser', 'appVersion', navigator.appVersion);
    addSignal('browser', 'vendor', navigator.vendor);
    addSignal('browser', 'vendorSub', navigator.vendorSub);
    addSignal('browser', 'product', navigator.product);
    addSignal('browser', 'productSub', navigator.productSub);
    addSignal('browser', 'language', navigator.language);
    addSignal('browser', 'languages', navigator.languages);
    addSignal('browser', 'cookieEnabled', navigator.cookieEnabled);
    addSignal('browser', 'doNotTrack', navigator.doNotTrack);
    addSignal('browser', 'onLine', navigator.onLine);
    
    // Plugins
    addSignal('browser', 'plugins.count', navigator.plugins.length);
    if (navigator.plugins.length > 0 && navigator.plugins.length < 20) {
        const pluginNames = [];
        for (let i = 0; i < Math.min(navigator.plugins.length, 10); i++) {
            pluginNames.push(navigator.plugins[i].name);
        }
        addSignal('browser', 'plugins.names', pluginNames);
    }
    
    addSignal('browser', 'mimeTypes.count', navigator.mimeTypes.length);
    addSignal('browser', 'pdfViewerEnabled', navigator.pdfViewerEnabled);
    
    // Canvas fingerprint
    try {
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        canvas.width = 200;
        canvas.height = 50;
        
        ctx.textBaseline = 'top';
        ctx.font = '14px "Arial"';
        ctx.textBaseline = 'alphabetic';
        ctx.fillStyle = '#f60';
        ctx.fillRect(125, 1, 62, 20);
        ctx.fillStyle = '#069';
        ctx.fillText('uR2NULL 🔍', 2, 15);
        ctx.fillStyle = 'rgba(102, 204, 0, 0.7)';
        ctx.fillText('uR2NULL 🔍', 4, 17);
        
        const dataURL = canvas.toDataURL();
        const hash = simpleHash(dataURL);
        addSignal('browser', 'canvas.fingerprint', hash);
        addSignal('browser', 'canvas.dataURLLength', dataURL.length);
    } catch (e) {
        addSignal('browser', 'canvas.blocked', true);
    }

    // WebGL - GPU information
    try {
        const canvas = document.createElement('canvas');
        const gl = canvas.getContext('webgl') || canvas.getContext('experimental-webgl');
        
        if (gl) {
            addSignal('browser', 'webgl.supported', true);
            
            // GPU details
            const debugInfo = gl.getExtension('WEBGL_debug_renderer_info');
            if (debugInfo) {
                const vendor = gl.getParameter(debugInfo.UNMASKED_VENDOR_WEBGL);
                const renderer = gl.getParameter(debugInfo.UNMASKED_RENDERER_WEBGL);
                addSignal('browser', 'webgl.vendor', vendor);
                addSignal('browser', 'webgl.renderer', renderer);
            }
            
            // WebGL capabilities
            addSignal('browser', 'webgl.version', gl.getParameter(gl.VERSION));
            addSignal('browser', 'webgl.shadingLanguageVersion', gl.getParameter(gl.SHADING_LANGUAGE_VERSION));
            addSignal('browser', 'webgl.maxTextureSize', gl.getParameter(gl.MAX_TEXTURE_SIZE));
            addSignal('browser', 'webgl.maxViewportDims', gl.getParameter(gl.MAX_VIEWPORT_DIMS));
            addSignal('browser', 'webgl.maxRenderbufferSize', gl.getParameter(gl.MAX_RENDERBUFFER_SIZE));
            addSignal('browser', 'webgl.maxVertexAttribs', gl.getParameter(gl.MAX_VERTEX_ATTRIBS));
            addSignal('browser', 'webgl.maxVertexUniformVectors', gl.getParameter(gl.MAX_VERTEX_UNIFORM_VECTORS));
            addSignal('browser', 'webgl.maxFragmentUniformVectors', gl.getParameter(gl.MAX_FRAGMENT_UNIFORM_VECTORS));
            addSignal('browser', 'webgl.maxVaryingVectors', gl.getParameter(gl.MAX_VARYING_VECTORS));
            addSignal('browser', 'webgl.maxTextureImageUnits', gl.getParameter(gl.MAX_TEXTURE_IMAGE_UNITS));
            addSignal('browser', 'webgl.maxCombinedTextureImageUnits', gl.getParameter(gl.MAX_COMBINED_TEXTURE_IMAGE_UNITS));
            addSignal('browser', 'webgl.maxCubeMapTextureSize', gl.getParameter(gl.MAX_CUBE_MAP_TEXTURE_SIZE));
            addSignal('browser', 'webgl.maxVertexTextureImageUnits', gl.getParameter(gl.MAX_VERTEX_TEXTURE_IMAGE_UNITS));
            
            // Extensions
            const extensions = gl.getSupportedExtensions();
            addSignal('browser', 'webgl.extensions', extensions);
            addSignal('browser', 'webgl.extensionsCount', extensions ? extensions.length : 0);
            
            // WebGL2
            const gl2 = canvas.getContext('webgl2');
            addSignal('browser', 'webgl2.supported', !!gl2);
        } else {
            addSignal('browser', 'webgl.supported', false);
        }
    } catch (e) {
        addSignal('browser', 'webgl.blocked', true);
    }

    // Audio context
    try {
        const AudioContext = window.AudioContext || window.webkitAudioContext;
        if (AudioContext) {
            const context = new AudioContext();
            addSignal('browser', 'audio.sampleRate', context.sampleRate);
            addSignal('browser', 'audio.state', context.state);
            addSignal('browser', 'audio.maxChannelCount', context.destination.maxChannelCount);
            addSignal('browser', 'audio.baseLatency', context.baseLatency);
            addSignal('browser', 'audio.outputLatency', context.outputLatency);
            context.close();
        }
    } catch (e) {}

    // Font detection
    try {
        const baseFonts = ['monospace', 'sans-serif', 'serif'];
        const testFonts = [
            'Arial', 'Verdana', 'Times New Roman', 'Courier New', 'Georgia',
            'Palatino', 'Garamond', 'Bookman', 'Comic Sans MS', 'Trebuchet MS',
            'Impact', 'Lucida Console', 'Tahoma', 'Helvetica', 'Century Gothic',
            'Calibri', 'Cambria', 'Consolas', 'Segoe UI', 'Roboto', 'SF Pro'
        ];
        
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        const testString = 'mmmmmmmmmmlli';
        const fontSize = '72px';
        
        const baseMeasurements = {};
        for (const baseFont of baseFonts) {
            ctx.font = `${fontSize} ${baseFont}`;
            baseMeasurements[baseFont] = ctx.measureText(testString).width;
        }
        
        const detectedFonts = [];
        for (const testFont of testFonts) {
            let detected = false;
            for (const baseFont of baseFonts) {
                ctx.font = `${fontSize} "${testFont}", ${baseFont}`;
                const width = ctx.measureText(testString).width;
                if (width !== baseMeasurements[baseFont]) {
                    detected = true;
                    break;
                }
            }
            if (detected) detectedFonts.push(testFont);
        }
        
        addSignal('browser', 'fonts.detected', detectedFonts);
        addSignal('browser', 'fonts.detectedCount', detectedFonts.length);
    } catch (e) {}

    // Client hints (Chromium)
    if (navigator.userAgentData) {
        addSignal('browser', 'clientHints.mobile', navigator.userAgentData.mobile);
        addSignal('browser', 'clientHints.platform', navigator.userAgentData.platform);
        addSignal('browser', 'clientHints.brands', navigator.userAgentData.brands);
        
        try {
            const hints = await navigator.userAgentData.getHighEntropyValues([
                'architecture', 'bitness', 'model', 'platformVersion', 
                'uaFullVersion', 'fullVersionList', 'wow64'
            ]);
            for (const [key, value] of Object.entries(hints)) {
                addSignal('browser', `clientHints.${key}`, value);
            }
        } catch (e) {}
    }
    
    // Feature detection
    const features = {
        'localStorage': typeof localStorage !== 'undefined',
        'sessionStorage': typeof sessionStorage !== 'undefined',
        'indexedDB': typeof indexedDB !== 'undefined',
        'webWorker': typeof Worker !== 'undefined',
        'serviceWorker': 'serviceWorker' in navigator,
        'webSocket': typeof WebSocket !== 'undefined',
        'webRTC': typeof RTCPeerConnection !== 'undefined',
        'webAssembly': typeof WebAssembly !== 'undefined',
        'notification': 'Notification' in window,
        'geolocation': 'geolocation' in navigator,
        'bluetooth': 'bluetooth' in navigator,
        'usb': 'usb' in navigator,
        'credentials': 'credentials' in navigator,
        'payment': 'PaymentRequest' in window,
        'share': 'share' in navigator,
    };
    
    for (const [feature, supported] of Object.entries(features)) {
        addSignal('browser', `features.${feature}`, supported);
    }
}

/**
 * Network signals collection
 */
function collectNetwork() {
    const conn = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
    
    if (conn) {
        addSignal('network', 'type', conn.type);
        addSignal('network', 'effectiveType', conn.effectiveType);
        addSignal('network', 'downlink', conn.downlink);
        addSignal('network', 'downlinkMax', conn.downlinkMax);
        addSignal('network', 'rtt', conn.rtt);
        addSignal('network', 'saveData', conn.saveData);
    }
    
    addSignal('network', 'online', navigator.onLine);

    // Connection timing
    const perfNav = performance.getEntriesByType('navigation')[0];
    if (perfNav) {
        addSignal('network', 'timing.dns', Math.round(perfNav.domainLookupEnd - perfNav.domainLookupStart));
        addSignal('network', 'timing.tcp', Math.round(perfNav.connectEnd - perfNav.connectStart));
        
        if (perfNav.secureConnectionStart > 0) {
            addSignal('network', 'timing.tls', Math.round(perfNav.connectEnd - perfNav.secureConnectionStart));
        }
        
        addSignal('network', 'timing.request', Math.round(perfNav.responseStart - perfNav.requestStart));
        addSignal('network', 'timing.response', Math.round(perfNav.responseEnd - perfNav.responseStart));
        addSignal('network', 'protocol', perfNav.nextHopProtocol);
        addSignal('network', 'transferSize', perfNav.transferSize);
    }
}

/**
 * Performance signals collection
 */
function collectPerformance() {
    const perfNav = performance.getEntriesByType('navigation')[0];
    
    if (perfNav) {
        addSignal('performance', 'navigation.type', perfNav.type);
        addSignal('performance', 'navigation.redirectCount', perfNav.redirectCount);
        
        // Timing
        addSignal('performance', 'timing.domInteractive', Math.round(perfNav.domInteractive - perfNav.fetchStart));
        addSignal('performance', 'timing.domContentLoaded', Math.round(perfNav.domContentLoadedEventEnd - perfNav.fetchStart));
        addSignal('performance', 'timing.domComplete', Math.round(perfNav.domComplete - perfNav.fetchStart));
        addSignal('performance', 'timing.loadEvent', Math.round(perfNav.loadEventEnd - perfNav.loadEventStart));
        addSignal('performance', 'timing.totalLoad', Math.round(perfNav.loadEventEnd - perfNav.fetchStart));
        
        // Transfer
        addSignal('performance', 'transfer.size', perfNav.transferSize);
        addSignal('performance', 'transfer.encodedBodySize', perfNav.encodedBodySize);
        addSignal('performance', 'transfer.decodedBodySize', perfNav.decodedBodySize);
        addSignal('performance', 'protocol', perfNav.nextHopProtocol);
    }

    // Paint timing
    const paintEntries = performance.getEntriesByType('paint');
    for (const entry of paintEntries) {
        addSignal('performance', `paint.${entry.name}`, Math.round(entry.startTime));
    }

    // Memory
    if (performance.memory) {
        addSignal('performance', 'memory.jsHeapSizeLimit', performance.memory.jsHeapSizeLimit);
        addSignal('performance', 'memory.totalJSHeapSize', performance.memory.totalJSHeapSize);
        addSignal('performance', 'memory.usedJSHeapSize', performance.memory.usedJSHeapSize);
        
        const usagePercent = (performance.memory.usedJSHeapSize / performance.memory.jsHeapSizeLimit * 100).toFixed(2);
        addSignal('performance', 'memory.usagePercent', parseFloat(usagePercent));
    }
    
    // Resources
    const resources = performance.getEntriesByType('resource');
    addSignal('performance', 'resources.count', resources.length);
    
    if (resources.length > 0) {
        const totalDuration = resources.reduce((sum, r) => sum + r.duration, 0);
        const totalSize = resources.reduce((sum, r) => sum + (r.transferSize || 0), 0);
        
        addSignal('performance', 'resources.totalDuration', Math.round(totalDuration));
        addSignal('performance', 'resources.totalSize', totalSize);
        addSignal('performance', 'resources.avgDuration', Math.round(totalDuration / resources.length));
    }
}

/**
 * Environment signals collection
 */
function collectEnvironment() {
    // Timezone
    const offset = new Date().getTimezoneOffset();
    addSignal('environment', 'timezone.offset', offset);
    
    try {
        const timezone = Intl.DateTimeFormat().resolvedOptions().timeZone;
        addSignal('environment', 'timezone.name', timezone);
    } catch (e) {}
    
    addSignal('environment', 'time.timestamp', Date.now());
    
    // Language
    try {
        const locale = Intl.DateTimeFormat().resolvedOptions();
        addSignal('environment', 'locale.calendar', locale.calendar);
        addSignal('environment', 'locale.numberingSystem', locale.numberingSystem);
        addSignal('environment', 'locale.locale', locale.locale);
    } catch (e) {}
    
    // Media preferences
    if (window.matchMedia) {
        const darkMode = window.matchMedia('(prefers-color-scheme: dark)').matches;
        const lightMode = window.matchMedia('(prefers-color-scheme: light)').matches;
        addSignal('environment', 'prefersColorScheme', darkMode ? 'dark' : (lightMode ? 'light' : 'no-preference'));
        addSignal('environment', 'prefersReducedMotion', window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        addSignal('environment', 'prefersReducedTransparency', window.matchMedia('(prefers-reduced-transparency: reduce)').matches);
        
        const contrastMore = window.matchMedia('(prefers-contrast: more)').matches;
        const contrastLess = window.matchMedia('(prefers-contrast: less)').matches;
        addSignal('environment', 'prefersContrast', contrastMore ? 'more' : (contrastLess ? 'less' : 'no-preference'));
    }
    
    // Storage
    try {
        localStorage.setItem('__test__', '__test__');
        localStorage.removeItem('__test__');
        addSignal('environment', 'localStorage', true);
    } catch (e) {
        addSignal('environment', 'localStorage', false);
    }
    
    try {
        sessionStorage.setItem('__test__', '__test__');
        sessionStorage.removeItem('__test__');
        addSignal('environment', 'sessionStorage', true);
    } catch (e) {
        addSignal('environment', 'sessionStorage', false);
    }
    
    addSignal('environment', 'indexedDB', typeof indexedDB !== 'undefined');
    
    // Storage quota
    if (navigator.storage?.estimate) {
        navigator.storage.estimate().then(estimate => {
            addSignal('environment', 'storage.quota', estimate.quota);
            addSignal('environment', 'storage.usage', estimate.usage);
            const usagePercent = (estimate.usage / estimate.quota * 100).toFixed(2);
            addSignal('environment', 'storage.usagePercent', parseFloat(usagePercent));
        }).catch(() => {});
    }
}

/**
 * Simple hash function
 */
function simpleHash(str) {
    let hash = 0;
    for (let i = 0; i < str.length; i++) {
        hash = ((hash << 5) - hash) + str.charCodeAt(i);
        hash = hash & hash;
    }
    return hash.toString(16);
}

/**
 * Count total signals
 */
function countSignals() {
    let count = 0;
    for (const category in signals) {
        count += Object.keys(signals[category]).length;
    }
    return count;
}

/**
 * Send signals to GENIUS
 */
async function sendToGenius() {
    updateStatus('Sending to GENIUS...', 'Analyzing signals');
    
    try {
        console.log('Sending signals to GENIUS:', signals);
        
        const response = await fetch(GENIUS_ENDPOINT, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ signals })
        });

        if (!response.ok) {
            const errorText = await response.text();
            console.error('GENIUS error response:', errorText);
            throw new Error(`HTTP ${response.status}: ${errorText}`);
        }

        const result = await response.json();
        displayResults(result);
    } catch (error) {
        console.error('GENIUS error:', error);
        displayError(error);
    }
}

/**
 * Update status display
 */
function updateStatus(title, description) {
    document.getElementById('status-title').textContent = title;
    document.getElementById('status-description').textContent = description;
}

/**
 * Update progress bar
 */
function updateProgress(percent, message) {
    document.getElementById('progress-bar').style.width = percent + '%';
    if (message) {
        updateStatus('Collecting Signals...', message);
    }
}

/**
 * Initialize on page load
 */
window.addEventListener('load', async () => {
    updateStatus('Initializing...', 'Preparing collectors');
    await new Promise(resolve => setTimeout(resolve, 500));
    
    await collectSignals();
    
    const totalSignals = countSignals();
    document.getElementById('signal-count-header').textContent = totalSignals;
    
    updateStatus('Processing...', `Collected ${totalSignals} signals, sending to GENIUS`);
    await new Promise(resolve => setTimeout(resolve, 500));
    
    await sendToGenius();
});
