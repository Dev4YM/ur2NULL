/**
 * UI Controller
 * Handles all UI interactions and display logic
 */

let currentTab = 'overview';
let geniusResponse = null;

/**
 * Switch between tabs
 */
function switchTab(tabName) {
    // Update tab buttons
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('bg-white/20', 'text-white');
        btn.classList.add('text-gray-300');
    });
    document.getElementById(`tab-${tabName}`).classList.add('bg-white/20', 'text-white');
    document.getElementById(`tab-${tabName}`).classList.remove('text-gray-300');
    
    // Update tab content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(`content-${tabName}`).classList.add('active');
    
    currentTab = tabName;
}

/**
 * Display results from GENIUS
 */
function displayResults(result) {
    geniusResponse = result;
    
    // Hide status card, show results
    document.getElementById('status-card').classList.add('hidden');
    document.getElementById('results-container').classList.remove('hidden');
    
    // Update signal counts
    const totalSignals = countSignals();
    document.getElementById('total-signal-count').textContent = totalSignals;
    
    // Populate all tabs
    populateOverviewTab(result);
    populateInferencesTab(result);
    populateEvidenceTab();
    populateSignalsTab();
}

/**
 * Populate Overview Tab - Human-readable summary
 */
function populateOverviewTab(result) {
    const container = document.getElementById('overview-content');
    
    // Extract key information
    const device = signals.device || {};
    const browser = signals.browser || {};
    const network = signals.network || {};
    const performance = signals.performance || {};
    const environment = signals.environment || {};
    
    // Build overview sections
    let html = '';
    
    // Device Summary
    html += `
        <div class="bg-white/5 rounded-xl p-6 border border-white/10">
            <h3 class="text-2xl font-bold text-purple-300 mb-4 flex items-center">
                <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                </svg>
                Your Device
            </h3>
            ${generateDeviceSummary(device, browser)}
        </div>
    `;
    
    // Hardware Summary
    html += `
        <div class="bg-white/5 rounded-xl p-6 border border-white/10">
            <h3 class="text-2xl font-bold text-purple-300 mb-4 flex items-center">
                <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z"></path>
                </svg>
                Your Hardware
            </h3>
            ${generateHardwareSummary(device, browser, performance)}
        </div>
    `;
    
    // Network Summary
    html += `
        <div class="bg-white/5 rounded-xl p-6 border border-white/10">
            <h3 class="text-2xl font-bold text-purple-300 mb-4 flex items-center">
                <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.111 16.404a5.5 5.5 0 017.778 0M12 20h.01m-7.08-7.071c3.904-3.905 10.236-3.905 14.141 0M1.394 9.393c5.857-5.857 15.355-5.857 21.213 0"></path>
                </svg>
                Your Network
            </h3>
            ${generateNetworkSummary(network)}
        </div>
    `;
    
    // Environment Summary
    html += `
        <div class="bg-white/5 rounded-xl p-6 border border-white/10">
            <h3 class="text-2xl font-bold text-purple-300 mb-4 flex items-center">
                <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                </svg>
                Your Environment
            </h3>
            ${generateEnvironmentSummary(environment)}
        </div>
    `;
    
    // What This Reveals
    html += `
        <div class="bg-gradient-to-br from-purple-900/50 to-pink-900/50 rounded-xl p-6 border border-purple-500/30">
            <h3 class="text-2xl font-bold text-purple-200 mb-4 flex items-center">
                <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path>
                </svg>
                What This Reveals About You
            </h3>
            ${generateRevelationsSummary(result)}
        </div>
    `;
    
    container.innerHTML = html;
}

function generateDeviceSummary(device, browser) {
    const width = device['screen.width']?.value || '?';
    const height = device['screen.height']?.value || '?';
    const ratio = device['screen.devicePixelRatio']?.value || 1;
    const touch = device['touch.supported']?.value;
    
    let html = `<div class="space-y-3 text-gray-300">`;
    html += `<p class="text-lg"><strong class="text-white">Screen:</strong> ${width}×${height}px`;
    if (ratio > 1) html += ` (${ratio}x Retina/HiDPI)`;
    html += `</p>`;
    
    if (touch) {
        html += `<p class="text-lg"><strong class="text-white">Input:</strong> Touchscreen with ${device['hardware.maxTouchPoints']?.value || 0} touch points</p>`;
    } else {
        html += `<p class="text-lg"><strong class="text-white">Input:</strong> Mouse/Keyboard (no touch)</p>`;
    }
    
    const orientation = device['screen.orientation.type']?.value;
    if (orientation) {
        html += `<p><strong class="text-white">Orientation:</strong> ${orientation}</p>`;
    }
    
    html += `</div>`;
    return html;
}

function generateHardwareSummary(device, browser, performance) {
    const cores = device['hardware.concurrency']?.value;
    const memory = device['hardware.deviceMemory']?.value;
    const gpu = browser['webgl.renderer']?.value;
    const heapLimit = performance['memory.jsHeapSizeLimit']?.value;
    
    let html = `<div class="space-y-4 text-gray-300">`;
    
    // CPU
    if (cores) {
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">CPU:</strong> ${cores} cores/threads</p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - Directly from <code>navigator.hardwareConcurrency</code>
                </p>
            </div>
        `;
    }
    
    // RAM - Enhanced detection
    if (memory) {
        // Browser reports memory, but it's often wrong for high-end systems
        const actualRAM = estimateActualRAM(memory, heapLimit, cores);
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">RAM:</strong> ${actualRAM.display}</p>
                <p class="text-xs text-gray-400 mb-2">
                    <span class="text-yellow-400">⚠ PREDICTED</span> - ${actualRAM.explanation}
                </p>
                <details class="text-xs text-gray-500">
                    <summary class="cursor-pointer">Why prediction?</summary>
                    <div class="mt-2 space-y-1">
                        <p>• Browser reports: ${memory}GB (<code>navigator.deviceMemory</code>)</p>
                        <p>• JS Heap Limit: ${(heapLimit / 1e9).toFixed(1)}GB</p>
                        <p>• CPU cores: ${cores}</p>
                        <p>• ${actualRAM.reasoning}</p>
                    </div>
                </details>
            </div>
        `;
    } else if (heapLimit) {
        const estimatedRAM = Math.round(heapLimit / 1e9 * 2);
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">RAM:</strong> ~${estimatedRAM}GB (estimated)</p>
                <p class="text-xs text-gray-400">
                    <span class="text-yellow-400">⚠ PREDICTED</span> - Estimated from JS heap limit (${(heapLimit / 1e9).toFixed(1)}GB). 
                    Actual RAM is likely higher. Browser doesn't expose exact amount.
                </p>
            </div>
        `;
    }
    
    // GPU
    if (gpu) {
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">GPU:</strong> ${gpu}</p>
                <p class="text-xs text-gray-400 mb-2">
                    <span class="text-green-400">✓ STRICT DATA</span> - Directly from WebGL <code>WEBGL_debug_renderer_info</code>
                </p>
                <p class="text-sm text-yellow-300">⚠️ Your exact graphics card model is visible to all websites through WebGL API</p>
            </div>
        `;
    }
    
    // Battery
    const battery = device['battery.level']?.value;
    if (battery !== undefined) {
        const charging = device['battery.charging']?.value;
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Battery:</strong> ${battery}% ${charging ? '(charging)' : '(on battery)'}</p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - From Battery Status API
                </p>
            </div>
        `;
    }
    
    html += `</div>`;
    return html;
}

function estimateActualRAM(reportedMemory, heapLimit, cores) {
    // Chrome's deviceMemory API is capped at 8GB
    // We can only estimate if we have strong indicators
    
    const heapGB = heapLimit / 1e9;
    
    // If browser reports a value, show it but note limitations
    if (reportedMemory) {
        if (reportedMemory >= 8 && cores >= 16 && heapGB > 3.5) {
            // Browser says 8GB but system profile suggests more
            return {
                display: `${reportedMemory}GB reported (likely more)`,
                explanation: `Browser API reports ${reportedMemory}GB but is capped at 8GB maximum. Your ${cores} CPU cores and ${heapGB.toFixed(2)}GB heap suggest you have more RAM.`,
                reasoning: `High-end CPU (${cores} cores) + large heap (${heapGB.toFixed(2)}GB) typically indicates 32GB+ RAM, but browser won't report above 8GB`
            };
        } else {
            return {
                display: `${reportedMemory}GB`,
                explanation: `Directly from browser's deviceMemory API`,
                reasoning: `Browser reports ${reportedMemory}GB via navigator.deviceMemory`
            };
        }
    } else if (heapLimit) {
        // No deviceMemory, estimate from heap
        const estimatedRAM = Math.round(heapGB * 2);
        return {
            display: `~${estimatedRAM}GB (estimated)`,
            explanation: `Browser doesn't expose deviceMemory. Estimated from JS heap limit (${heapGB.toFixed(2)}GB). Actual RAM is likely higher.`,
            reasoning: `JS heap limit is typically 25-50% of available RAM`
        };
    } else {
        return {
            display: "Unknown",
            explanation: "Browser doesn't expose memory information",
            reasoning: "Neither deviceMemory nor heap limit available"
        };
    }
}

function generateNetworkSummary(network) {
    const type = network['effectiveType']?.value;
    const rtt = network['rtt']?.value;
    const downlink = network['downlink']?.value;
    const protocol = network['protocol']?.value;
    
    let html = `<div class="space-y-4 text-gray-300">`;
    
    // Connection type
    if (type) {
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Connection:</strong> ${type.toUpperCase()}`;
        if (downlink) html += ` (${downlink} Mbps)`;
        html += `</p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - From Network Information API
                </p>
            </div>
        `;
    }
    
    // Latency
    if (rtt !== undefined) {
        let quality = 'Excellent';
        let qualityColor = 'text-green-400';
        if (rtt > 100) {
            quality = 'Poor';
            qualityColor = 'text-red-400';
        } else if (rtt > 50) {
            quality = 'Good';
            qualityColor = 'text-yellow-400';
        }
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Latency:</strong> ${rtt}ms <span class="${qualityColor}">(${quality})</span></p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - Round-trip time from Network Information API
                </p>
            </div>
        `;
    }
    
    // Connection timing
    const dns = network['timing.dns']?.value;
    const tcp = network['timing.tcp']?.value;
    const tls = network['timing.tls']?.value;
    if (dns !== undefined || tcp !== undefined) {
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Connection Breakdown:</strong></p>
                <div class="text-sm space-y-1 ml-4">
        `;
        if (dns !== undefined) html += `<p>• DNS Lookup: ${dns}ms</p>`;
        if (tcp !== undefined) html += `<p>• TCP Handshake: ${tcp}ms</p>`;
        if (tls !== undefined) html += `<p>• TLS Negotiation: ${tls}ms</p>`;
        html += `
                </div>
                <p class="text-xs text-gray-400 mt-2">
                    <span class="text-green-400">✓ STRICT DATA</span> - From Navigation Timing API
                </p>
            </div>
        `;
    }
    
    // Protocol
    if (protocol) {
        const protocolName = protocol === 'h2' ? 'HTTP/2' : protocol === 'h3' ? 'HTTP/3 (QUIC)' : protocol;
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Protocol:</strong> ${protocolName}</p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - From Navigation Timing API
                </p>
            </div>
        `;
    }
    
    html += `</div>`;
    return html;
}

function generateEnvironmentSummary(environment) {
    const timezone = environment['timezone.name']?.value || 'Unknown';
    const timezoneOffset = environment['timezone.offset']?.value;
    const colorScheme = environment['prefersColorScheme']?.value;
    const localStorage = environment['localStorage']?.value;
    const locale = environment['locale.locale']?.value;
    
    let html = `<div class="space-y-4 text-gray-300">`;
    
    // Timezone
    html += `
        <div class="bg-black/20 rounded-lg p-4">
            <p class="text-lg mb-2"><strong class="text-white">Timezone:</strong> ${timezone}</p>
            <p class="text-xs text-gray-400 mb-2">
                <span class="text-green-400">✓ STRICT DATA</span> - From <code>Intl.DateTimeFormat().resolvedOptions().timeZone</code>
            </p>
            <p class="text-xs text-gray-500">
                Offset: ${timezoneOffset ? (timezoneOffset / -60).toFixed(1) : '?'} hours from UTC
            </p>
        </div>
    `;
    
    // Locale
    if (locale) {
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Locale:</strong> ${locale}</p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - Your browser's language/region settings
                </p>
            </div>
        `;
    }
    
    // Theme
    if (colorScheme) {
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <p class="text-lg mb-2"><strong class="text-white">Theme Preference:</strong> ${colorScheme === 'dark' ? 'Dark Mode' : 'Light Mode'}</p>
                <p class="text-xs text-gray-400">
                    <span class="text-green-400">✓ STRICT DATA</span> - From CSS media query <code>prefers-color-scheme</code>
                </p>
            </div>
        `;
    }
    
    // Storage
    html += `
        <div class="bg-black/20 rounded-lg p-4">
            <p class="text-lg mb-2"><strong class="text-white">Storage:</strong> `;
    if (localStorage) {
        html += `LocalStorage enabled</p>`;
    } else {
        html += `LocalStorage blocked (privacy-conscious)</p>`;
    }
    html += `
            <p class="text-xs text-gray-400">
                <span class="text-green-400">✓ STRICT DATA</span> - Tested by attempting to write to localStorage
            </p>
        </div>
    `;
    
    html += `</div>`;
    return html;
}

function generateRevelationsSummary(result) {
    let html = `<div class="space-y-4 text-gray-200">`;
    
    html += `<p class="text-lg leading-relaxed mb-4">Based on the <strong class="text-purple-400">${countSignals()} signals</strong> collected, here's what can be determined:</p>`;
    
    // IP & Location section
    const ipData = result.metadata?.ipData || geniusResponse?.metadata?.ipData;
    if (ipData) {
        const coords = ipData.latitude && ipData.longitude ? 
            `${ipData.latitude.toFixed(4)}, ${ipData.longitude.toFixed(4)}` : 'Unknown';
        
        html += `
            <div class="bg-purple-900/30 rounded-lg p-4 border border-purple-500/30">
                <h4 class="text-xl font-bold text-purple-300 mb-3">📍 Your IP & Location</h4>
                <div class="space-y-2 text-sm">
                    <p><strong>IP Address:</strong> ${ipData.address || 'Hidden'} <span class="text-gray-400">(${ipData.type || 'IPv4'})</span></p>
                    <p><strong>Location:</strong> ${ipData.city || 'Unknown'}, ${ipData.region || 'Unknown'}, ${ipData.country || 'Unknown'}</p>
                    ${ipData.postal_code ? `<p><strong>Postal Code:</strong> ${ipData.postal_code}</p>` : ''}
                    <p><strong>Coordinates:</strong> ${coords}</p>
                    <p><strong>ISP/Organization:</strong> ${ipData.organization || 'Unknown'}</p>
                    <p><strong>ASN:</strong> AS${ipData.asn || '0'}</p>
                    ${ipData.connection_type ? `<p><strong>Connection Type:</strong> ${ipData.connection_type}</p>` : ''}
                    ${ipData.reverse_dns ? `<p><strong>Reverse DNS:</strong> ${ipData.reverse_dns}</p>` : ''}
                    ${ipData.time_zone ? `<p><strong>IP Timezone:</strong> ${ipData.time_zone}</p>` : ''}
                    ${ipData.datacenter ? `<p class="text-yellow-300">⚠️ Datacenter IP detected</p>` : ''}
                    ${ipData.vpn_probability > 0.3 ? `<p class="text-yellow-300">⚠️ VPN/Proxy probability: ${(ipData.vpn_probability * 100).toFixed(0)}%</p>` : ''}
                    <p class="text-xs text-gray-400 mt-3">
                        <span class="text-yellow-400">⚠ PREDICTED</span> - Location from GeoIP database lookup of your IP address. 
                        Accuracy: ~${ipData.accuracy_radius || '50'} km radius. Your IP reveals your approximate location, ISP, 
                        and whether you're using a VPN/proxy.
                    </p>
                </div>
            </div>
        `;
    }
    
    html += `
        <div class="bg-black/20 rounded-lg p-4">
            <h4 class="text-lg font-bold text-white mb-3">What Can Be Inferred:</h4>
            <div class="space-y-3 text-sm">
                <div>
                    <p class="font-semibold text-purple-300">✓ Device Type (Desktop/Mobile/Tablet)</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from screen size + touch capability + pointer type
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ Exact GPU Model</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-green-400">STRICT</span> from WebGL debug info - no prediction needed
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ Performance Tier (Budget/Mid/High-end)</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from CPU cores + RAM + GPU + performance metrics
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ Operating System & Version</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from user agent + platform + client hints
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ City-Level Location</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from IP geolocation + timezone verification
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ Economic Status Indicators</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from hardware quality (high-end GPU = higher income)
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ VPN/Proxy Usage</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from IP datacenter detection + timezone/location mismatch
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ Privacy Awareness Level</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-yellow-400">PREDICTED</span> from DNT header + cookie settings + storage blocking
                    </p>
                </div>
                
                <div>
                    <p class="font-semibold text-purple-300">✓ Unique Browser Fingerprint</p>
                    <p class="text-xs text-gray-400 ml-4">
                        <span class="text-green-400">STRICT</span> from Canvas + WebGL + Audio rendering = unique identifier
                    </p>
                </div>
            </div>
        </div>
    `;
    
    html += `
        <div class="bg-gradient-to-r from-yellow-900/30 to-red-900/30 rounded-lg p-4 border border-yellow-500/30">
            <p class="text-lg font-semibold text-yellow-300 mb-2">This is what "you are too null" means.</p>
            <p class="leading-relaxed text-sm">
                You think you're anonymous. But your browser is broadcasting your entire computing environment to every website you visit. 
                <strong>No permission needed. No exploits. Just legitimate APIs.</strong>
            </p>
            <p class="text-xs text-gray-400 mt-3">
                <strong>STRICT DATA</strong> = Directly from browser APIs, no interpretation needed<br>
                <strong>PREDICTED</strong> = Statistical inference from multiple signals, has confidence score
            </p>
        </div>
    `;
    
    html += `</div>`;
    return html;
}

/**
 * Populate Inferences Tab
 */
function populateInferencesTab(result) {
    const container = document.getElementById('inferences-list');
    
    if (!result.inferences || result.inferences.length === 0) {
        container.innerHTML = '<p class="text-gray-400 text-lg">No inferences generated. GENIUS may be unavailable.</p>';
        return;
    }
    
    // Group inferences by category
    const categories = {
        'device_class': { title: '🖥️ Device Type', inferences: [] },
        'hardware_gpu': { title: '🎮 Graphics Card', inferences: [] },
        'hardware_display': { title: '🖼️ Display Configuration', inferences: [] },
        'performance_tier': { title: '⚡ Performance Tier', inferences: [] },
        'operating_system': { title: '💻 Operating System', inferences: [] },
        'browser_info': { title: '🌐 Browser & Ecosystem', inferences: [] },
        'network_quality': { title: '📡 Network Quality', inferences: [] },
        'location': { title: '📍 Geographic Location', inferences: [] },
        'location_verification': { title: '🕐 Timezone Analysis', inferences: [] },
        'vpn_detection': { title: '🔒 VPN/Proxy Detection', inferences: [] },
        'privacy': { title: '🛡️ Privacy Awareness', inferences: [] },
        'security': { title: '🔐 Security Posture', inferences: [] },
        'fingerprinting': { title: '👤 Browser Fingerprint', inferences: [] },
        'economic_status': { title: '💰 Economic Indicators', inferences: [] },
        'usage_patterns': { title: '📊 Usage Patterns', inferences: [] },
        'other': { title: '📋 Other Inferences', inferences: [] }
    };
    
    // Sort inferences into categories
    result.inferences.forEach(inf => {
        const category = inf.category || 'other';
        if (categories[category]) {
            categories[category].inferences.push(inf);
        } else {
            categories['other'].inferences.push(inf);
        }
    });
    
    let html = '';
    
    // Render each category
    Object.entries(categories).forEach(([key, cat]) => {
        if (cat.inferences.length === 0) return;
        
        html += `
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-purple-300 mb-4 border-l-4 border-purple-500 pl-4">${cat.title}</h3>
                <div class="space-y-4">
        `;
        
        cat.inferences.forEach(inf => {
            html += createInferenceCard(inf);
        });
        
        html += `
                </div>
            </div>
        `;
    });
    
    container.innerHTML = html;
}

function createInferenceCard(inference) {
    const confidenceColor = inference.confidence >= 0.8 ? 'text-green-400' : 
                           inference.confidence >= 0.5 ? 'text-yellow-400' : 'text-red-400';
    
    const confidenceBg = inference.confidence >= 0.8 ? 'bg-green-500/20' : 
                        inference.confidence >= 0.5 ? 'bg-yellow-500/20' : 'bg-red-500/20';
    
    return `
        <div class="bg-white/5 rounded-xl p-6 border border-white/10 hover:border-purple-500/50 transition">
            <div class="flex items-start justify-between mb-3">
                <h3 class="text-2xl font-semibold text-purple-300 flex-1">${inference.claim}</h3>
                <span class="px-4 py-2 rounded-full text-sm font-bold ${confidenceColor} ${confidenceBg} ml-4">
                    ${(inference.confidence * 100).toFixed(0)}% confidence
                </span>
            </div>
            <p class="text-gray-300 mb-4 text-lg leading-relaxed">${inference.explanation}</p>
            ${inference.evidence ? `
                <details class="text-sm">
                    <summary class="cursor-pointer text-gray-400 hover:text-gray-300 font-semibold">View Evidence</summary>
                    <pre class="mt-3 bg-black/30 p-4 rounded text-xs overflow-x-auto">${JSON.stringify(inference.evidence, null, 2)}</pre>
                </details>
            ` : ''}
        </div>
    `;
}

/**
 * Populate Evidence Tab - Organized by category
 */
function populateEvidenceTab() {
    const container = document.getElementById('evidence-categories');
    
    const categories = {
        'device': { name: 'Device Signals', icon: '🖥️', color: 'purple' },
        'browser': { name: 'Browser Signals', icon: '🌐', color: 'blue' },
        'network': { name: 'Network Signals', icon: '📡', color: 'green' },
        'performance': { name: 'Performance Signals', icon: '⚡', color: 'yellow' },
        'environment': { name: 'Environment Signals', icon: '🌍', color: 'pink' }
    };
    
    let html = '';
    
    for (const [categoryKey, categoryInfo] of Object.entries(categories)) {
        const categorySignals = signals[categoryKey];
        if (!categorySignals) continue;
        
        const signalCount = Object.keys(categorySignals).length;
        
        html += `
            <div class="bg-white/5 rounded-xl border border-white/10">
                <button onclick="toggleCategory('${categoryKey}')" class="w-full p-6 text-left flex items-center justify-between hover:bg-white/5 transition rounded-xl">
                    <div class="flex items-center">
                        <span class="text-3xl mr-4">${categoryInfo.icon}</span>
                        <div>
                            <h3 class="text-2xl font-bold text-${categoryInfo.color}-300">${categoryInfo.name}</h3>
                            <p class="text-gray-400">${signalCount} signals collected</p>
                        </div>
                    </div>
                    <svg class="w-6 h-6 text-gray-400 transform transition-transform" id="arrow-${categoryKey}" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                    </svg>
                </button>
                <div id="category-${categoryKey}" class="hidden p-6 pt-0">
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        ${generateSignalCards(categorySignals)}
                    </div>
                </div>
            </div>
        `;
    }
    
    container.innerHTML = html;
}

function generateSignalCards(categorySignals) {
    let html = '';
    
    for (const [key, signal] of Object.entries(categorySignals)) {
        let displayValue = signal.value;
        
        // Format value for display
        if (Array.isArray(displayValue)) {
            if (displayValue.length > 5) {
                displayValue = `[${displayValue.length} items]`;
            } else {
                displayValue = JSON.stringify(displayValue);
            }
        } else if (typeof displayValue === 'object') {
            displayValue = JSON.stringify(displayValue);
        } else if (typeof displayValue === 'number' && displayValue > 1000000) {
            // Format large numbers
            displayValue = (displayValue / 1000000).toFixed(1) + 'M';
        }
        
        html += `
            <div class="bg-black/20 rounded-lg p-4">
                <div class="text-sm text-gray-400 mb-1">${key}</div>
                <div class="text-lg font-semibold text-white break-all">${displayValue}</div>
                ${signal.metadata && Object.keys(signal.metadata).length > 0 ? `
                    <div class="text-xs text-gray-500 mt-2">${JSON.stringify(signal.metadata)}</div>
                ` : ''}
            </div>
        `;
    }
    
    return html;
}

function toggleCategory(categoryKey) {
    const content = document.getElementById(`category-${categoryKey}`);
    const arrow = document.getElementById(`arrow-${categoryKey}`);
    
    if (content.classList.contains('hidden')) {
        content.classList.remove('hidden');
        arrow.classList.add('rotate-180');
    } else {
        content.classList.add('hidden');
        arrow.classList.remove('rotate-180');
    }
}

/**
 * Populate Raw Signals Tab
 */
function populateSignalsTab() {
    document.getElementById('signals-json').textContent = JSON.stringify(signals, null, 2);
}

/**
 * Copy signals to clipboard
 */
function copySignals() {
    const json = JSON.stringify(signals, null, 2);
    navigator.clipboard.writeText(json).then(() => {
        alert('Signals copied to clipboard!');
    }).catch(err => {
        console.error('Failed to copy:', err);
    });
}

/**
 * Download signals as JSON file
 */
function downloadSignals() {
    const json = JSON.stringify(signals, null, 2);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `ur2null-signals-${Date.now()}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

/**
 * Display error (fallback to demo mode)
 */
function displayError(error) {
    document.getElementById('status-spinner').innerHTML = `
        <svg class="w-10 h-10 text-yellow-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path>
        </svg>
    `;
    updateStatus('GENIUS Unavailable', 'Running in demo mode with example inferences');
    
    // Generate demo inferences after a delay
    setTimeout(() => {
        const demoResult = generateDemoInferences();
        displayResults(demoResult);
    }, 1500);
}

/**
 * Generate demo inferences when GENIUS is unavailable
 */
function generateDemoInferences() {
    const device = signals.device || {};
    const browser = signals.browser || {};
    const network = signals.network || {};
    
    const inferences = [];
    
    // Device class
    const screenWidth = device['screen.width']?.value || 1920;
    const touch = device['touch.supported']?.value || false;
    
    if (screenWidth >= 1024 && !touch) {
        inferences.push({
            claim: 'Desktop Computer',
            confidence: 0.92,
            explanation: `Screen resolution (${screenWidth}px wide), lack of touch support, and hardware characteristics suggest a desktop computer.`,
            evidence: { screenWidth, touch },
            category: 'device_class'
        });
    }
    
    // GPU
    const gpu = browser['webgl.renderer']?.value;
    if (gpu) {
        inferences.push({
            claim: `Graphics Card: ${gpu}`,
            confidence: 0.98,
            explanation: `WebGL reports: ${gpu}. Your exact GPU model is visible to all websites through the WebGL API.`,
            evidence: { gpu },
            category: 'hardware_gpu'
        });
    }
    
    // Network
    const rtt = network['rtt']?.value;
    if (rtt && rtt < 100) {
        inferences.push({
            claim: 'High-Speed Connection',
            confidence: 0.85,
            explanation: `Low RTT (${rtt}ms) indicates a fast, stable connection.`,
            evidence: { rtt },
            category: 'network_quality'
        });
    }
    
    return {
        inferences,
        metadata: {
            signalsReceived: countSignals(),
            inferencesGenerated: inferences.length,
            processingTime: 42,
            timestamp: Date.now(),
            demoMode: true
        }
    };
}
