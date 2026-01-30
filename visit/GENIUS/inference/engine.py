"""
Inference Engine
Core inference logic that generates probabilistic claims from signals

This is where the intelligence lives. The engine:
1. Analyzes normalized signals
2. Applies inference rules
3. Generates probabilistic claims
4. Provides evidence and reasoning

All inferences are statistical - never deterministic.
"""

import logging
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)


class InferenceEngine:
    """
    Main inference engine
    
    Generates statistical inferences from enriched signals
    """
    
    def __init__(self):
        """Initialize inference engine"""
        logger.info("Initializing inference engine")
        self.inference_rules = self._load_inference_rules()
    
    def _load_inference_rules(self) -> Dict[str, Any]:
        """Load inference rules and thresholds"""
        return {
            "device_class": {
                "desktop_screen_min": 1024,
                "mobile_screen_max": 768,
                "tablet_screen_range": (768, 1024),
            },
            "performance_tier": {
                "high_end_cores": 12,
                "high_end_memory": 16,
                "mid_range_cores": 6,
                "mid_range_memory": 8,
            },
            "network_quality": {
                "excellent_rtt": 30,
                "good_rtt": 100,
                "poor_rtt": 200,
            }
        }
    
    def infer(self, enriched_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Run all inference rules on enriched data
        
        Args:
            enriched_data: Enriched signals with IP data and baselines
            
        Returns:
            List of inferences (confidence scores added later)
        """
        signals = enriched_data.get("signals", {})
        ip_data = enriched_data.get("ip", {})
        baselines = enriched_data.get("baselines", {})
        
        logger.debug("Running inference engine...")
        
        inferences = []
        
        # Device class inference
        device_inf = self._infer_device_class(signals)
        if device_inf:
            inferences.append(device_inf)
        
        # GPU inference
        gpu_inf = self._infer_gpu(signals)
        if gpu_inf:
            inferences.append(gpu_inf)
        
        # Performance tier
        perf_inf = self._infer_performance_tier(signals, baselines)
        if perf_inf:
            inferences.append(perf_inf)
        
        # Operating system
        os_inf = self._infer_operating_system(signals)
        if os_inf:
            inferences.append(os_inf)
        
        # Network quality
        net_inf = self._infer_network_quality(signals, baselines)
        if net_inf:
            inferences.append(net_inf)
        
        # Location inference
        loc_inf = self._infer_location(signals, ip_data)
        if loc_inf:
            inferences.append(loc_inf)
        
        # Privacy awareness
        priv_inf = self._infer_privacy_awareness(signals)
        if priv_inf:
            inferences.append(priv_inf)
        
        # VPN detection
        vpn_inf = self._infer_vpn_usage(signals, ip_data)
        if vpn_inf:
            inferences.append(vpn_inf)
        
        # Browser fingerprint uniqueness
        fp_inf = self._infer_fingerprint_uniqueness(signals)
        if fp_inf:
            inferences.append(fp_inf)
        
        # Screen configuration
        screen_inf = self._infer_screen_config(signals, baselines)
        if screen_inf:
            inferences.append(screen_inf)
        
        # Economic indicators
        econ_inf = self._infer_economic_indicators(signals)
        if econ_inf:
            inferences.append(econ_inf)
        
        # Usage patterns
        usage_inf = self._infer_usage_patterns(signals)
        if usage_inf:
            inferences.append(usage_inf)
        
        # Browser ecosystem
        browser_inf = self._infer_browser_ecosystem(signals)
        if browser_inf:
            inferences.append(browser_inf)
        
        # Time zone analysis
        tz_inf = self._infer_timezone_analysis(signals, ip_data)
        if tz_inf:
            inferences.append(tz_inf)
        
        # Security posture
        sec_inf = self._infer_security_posture(signals)
        if sec_inf:
            inferences.append(sec_inf)
        
        logger.info(f"Generated {len(inferences)} inferences")
        return inferences
    
    def _infer_device_class(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer device class: desktop, mobile, tablet"""
        device = signals.get("device", {})
        
        width = self._get_value(device, "screen.width", 0)
        height = self._get_value(device, "screen.height", 0)
        touch = self._get_value(device, "touch.supported", False)
        max_touch = self._get_value(device, "hardware.maxTouchPoints", 0)
        hover = self._get_value(device, "hover.capable", True)
        pointer_fine = self._get_value(device, "pointer.fine", True)
        cores = self._get_value(device, "hardware.concurrency", 0)
        
        # Scoring system
        desktop_score = 0
        mobile_score = 0
        tablet_score = 0
        
        # Screen size indicators
        if width >= 1024:
            desktop_score += 3
        elif width < 768:
            mobile_score += 3
        else:
            tablet_score += 3
        
        # Touch indicators
        if not touch:
            desktop_score += 2
        elif touch and max_touch > 0:
            if max_touch >= 5:
                tablet_score += 2
            else:
                mobile_score += 2
        
        # Pointer indicators
        if hover and pointer_fine:
            desktop_score += 2
        elif not hover:
            mobile_score += 1
        
        # CPU cores
        if cores >= 8:
            desktop_score += 1
        elif cores <= 4:
            mobile_score += 1
        
        # Determine winner
        scores = [
            ("Desktop Computer", desktop_score, "device_class"),
            ("Mobile Phone", mobile_score, "device_class"),
            ("Tablet Device", tablet_score, "device_class"),
        ]
        
        claim, score, category = max(scores, key=lambda x: x[1])
        
        if score < 3:  # Not enough evidence
            return None
        
        return {
            "claim": claim,
            "confidence": 0.0,  # Will be scored later
            "explanation": self._explain_device_class(claim, width, height, touch, cores),
            "evidence": {
                "screen_width": width,
                "screen_height": height,
                "touch_supported": touch,
                "max_touch_points": max_touch,
                "hover_capable": hover,
                "cpu_cores": cores,
                "score": score,
            },
            "category": category
        }
    
    def _explain_device_class(self, claim: str, width: int, height: int, touch: bool, cores: int) -> str:
        """Generate explanation for device class inference"""
        parts = []
        
        if "Desktop" in claim:
            parts.append(f"{width}×{height}px screen")
            if not touch:
                parts.append("no touch support")
            if cores:
                parts.append(f"{cores} CPU cores")
            parts.append("mouse/keyboard input detected")
            return f"Identified as desktop computer based on: {', '.join(parts)}."
        
        elif "Mobile" in claim:
            parts.append(f"small screen ({width}×{height}px)")
            if touch:
                parts.append("touch input")
            parts.append("mobile-optimized pointer")
            return f"Identified as mobile phone based on: {', '.join(parts)}."
        
        elif "Tablet" in claim:
            parts.append(f"medium screen ({width}×{height}px)")
            if touch:
                parts.append("multi-touch support")
            return f"Identified as tablet device based on: {', '.join(parts)}."
        
        return "Device class determined from screen size and input methods."
    
    def _infer_gpu(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer GPU information from WebGL"""
        browser = signals.get("browser", {})
        
        renderer = self._get_value(browser, "webgl.renderer")
        vendor = self._get_value(browser, "webgl.vendor")
        
        if not renderer:
            return None
        
        # Classify GPU tier
        renderer_lower = renderer.lower()
        tier = "Unknown"
        
        if any(x in renderer_lower for x in ['rtx 40', 'rtx 50', 'rx 7900', 'rx 7800']):
            tier = "Flagship Gaming GPU (2023-2024)"
        elif any(x in renderer_lower for x in ['rtx 30', 'rtx 20', 'rx 6', 'rx 5']):
            tier = "High-End Gaming GPU"
        elif any(x in renderer_lower for x in ['gtx 16', 'gtx 10', 'rx 5', 'radeon pro']):
            tier = "Mid-Range GPU"
        elif any(x in renderer_lower for x in ['intel', 'uhd', 'iris', 'hd graphics']):
            tier = "Integrated Graphics"
        elif any(x in renderer_lower for x in ['apple', 'm1', 'm2', 'm3', 'm4']):
            tier = "Apple Silicon GPU"
        elif any(x in renderer_lower for x in ['quadro', 'tesla', 'a100', 'a6000']):
            tier = "Professional/Workstation GPU"
        
        gpu_info = f"{vendor} - {renderer}" if vendor else renderer
        
        return {
            "claim": f"Graphics Card: {gpu_info}",
            "confidence": 0.0,
            "explanation": f"WebGL reports: {renderer}. This is classified as: {tier}. Your exact GPU model is visible to all websites through the WebGL API.",
            "evidence": {
                "webgl_renderer": renderer,
                "webgl_vendor": vendor,
                "tier": tier,
            },
            "category": "hardware_gpu"
        }
    
    def _infer_performance_tier(self, signals: Dict[str, Any], baselines: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer overall device performance tier"""
        device = signals.get("device", {})
        performance = signals.get("performance", {})
        
        cores = self._get_value(device, "hardware.concurrency", 0)
        memory = self._get_value(device, "hardware.deviceMemory")
        heap_limit = self._get_value(performance, "memory.jsHeapSizeLimit", 0)
        
        # Calculate performance score
        score = 0
        
        # CPU score
        if cores >= 16:
            score += 4
        elif cores >= 12:
            score += 3
        elif cores >= 8:
            score += 2
        elif cores >= 4:
            score += 1
        
        # Memory score
        if memory:
            if memory >= 64:
                score += 4
            elif memory >= 32:
                score += 3
            elif memory >= 16:
                score += 2
            elif memory >= 8:
                score += 1
        elif heap_limit:
            # Estimate from heap
            estimated_ram = heap_limit / (1024**3) * 2
            if estimated_ram >= 32:
                score += 3
            elif estimated_ram >= 16:
                score += 2
            elif estimated_ram >= 8:
                score += 1
        
        # Determine tier
        if score >= 7:
            tier = "High-End Workstation/Gaming PC"
        elif score >= 5:
            tier = "Upper Mid-Range Desktop/Laptop"
        elif score >= 3:
            tier = "Mid-Range Device"
        elif score >= 1:
            tier = "Budget/Entry-Level Device"
        else:
            tier = "Low-End/Mobile Device"
        
        parts = []
        if cores:
            parts.append(f"{cores} CPU cores")
        if memory:
            parts.append(f"{memory}GB RAM")
        elif heap_limit:
            parts.append(f"{heap_limit/(1024**3):.1f}GB JS heap limit")
        
        explanation = f"Performance score: {score}/10. Based on: {', '.join(parts)}. This indicates a {tier.lower()}."
        
        return {
            "claim": f"Performance Tier: {tier}",
            "confidence": 0.0,
            "explanation": explanation,
            "evidence": {
                "cores": cores,
                "memory_gb": memory,
                "heap_limit_gb": heap_limit / (1024**3) if heap_limit else None,
                "score": score,
            },
            "category": "device_performance"
        }
    
    def _infer_operating_system(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer operating system"""
        browser = signals.get("browser", {})
        device = signals.get("device", {})
        
        user_agent = self._get_value(browser, "userAgent", "")
        platform = self._get_value(device, "hardware.platform", "")
        client_platform = self._get_value(browser, "clientHints.platform", "")
        
        os_name = "Unknown"
        
        # Client hints (most accurate)
        if client_platform:
            os_name = client_platform
        # User agent parsing
        elif "Windows NT 10" in user_agent:
            os_name = "Windows 10/11"
        elif "Windows" in user_agent:
            os_name = "Windows"
        elif "Mac OS X" in user_agent or "Macintosh" in user_agent:
            # Extract version if possible
            import re
            match = re.search(r'Mac OS X (\d+)[_.](\d+)', user_agent)
            if match:
                major, minor = match.groups()
                os_name = f"macOS {major}.{minor}"
            else:
                os_name = "macOS"
        elif "Linux" in user_agent and "Android" not in user_agent:
            os_name = "Linux"
        elif "Android" in user_agent:
            match = re.search(r'Android (\d+)', user_agent)
            if match:
                os_name = f"Android {match.group(1)}"
            else:
                os_name = "Android"
        elif "iPhone" in user_agent or "iPad" in user_agent:
            os_name = "iOS/iPadOS"
        
        if os_name == "Unknown":
            return None
        
        return {
            "claim": f"Operating System: {os_name}",
            "confidence": 0.0,
            "explanation": f"Detected {os_name} from user agent string and platform information. Platform reported as: {platform or client_platform or 'unknown'}.",
            "evidence": {
                "platform": platform,
                "client_platform": client_platform,
                "user_agent_snippet": user_agent[:100],
            },
            "category": "operating_system"
        }
    
    def _infer_network_quality(self, signals: Dict[str, Any], baselines: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer network quality"""
        network = signals.get("network", {})
        
        rtt = self._get_value(network, "rtt")
        downlink = self._get_value(network, "downlink")
        effective_type = self._get_value(network, "effectiveType")
        
        if not rtt and not effective_type:
            return None
        
        # Determine quality
        if rtt:
            if rtt < 30:
                quality = "Excellent"
            elif rtt < 100:
                quality = "Good"
            elif rtt < 200:
                quality = "Fair"
            else:
                quality = "Poor"
        else:
            quality = "Unknown"
        
        parts = []
        if rtt is not None:
            parts.append(f"RTT {rtt}ms")
        if downlink:
            parts.append(f"{downlink} Mbps downlink")
        if effective_type:
            parts.append(f"effective type: {effective_type}")
        
        explanation = f"Network quality: {quality}. " + ", ".join(parts) + "."
        
        return {
            "claim": f"Network Quality: {quality}",
            "confidence": 0.0,
            "explanation": explanation,
            "evidence": {
                "rtt": rtt,
                "downlink": downlink,
                "effectiveType": effective_type,
            },
            "category": "network_quality"
        }
    
    def _infer_location(self, signals: Dict[str, Any], ip_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer geographic location"""
        city = ip_data.get("city", "Unknown")
        region = ip_data.get("region", "Unknown")
        country = ip_data.get("country", "Unknown")
        
        if city == "Unknown" and country == "Unknown":
            return None
        
        location_str = f"{city}, {region}, {country}"
        if city == "Unknown":
            location_str = f"{country}"
        
        return {
            "claim": f"Location: {location_str}",
            "confidence": 0.0,
            "explanation": f"IP geolocation indicates {location_str}. Accuracy radius: {ip_data.get('accuracy_radius', 'unknown')} km.",
            "evidence": {
                "city": city,
                "region": region,
                "country": country,
                "latitude": ip_data.get("latitude"),
                "longitude": ip_data.get("longitude"),
            },
            "category": "location"
        }
    
    def _infer_privacy_awareness(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer privacy awareness level"""
        browser = signals.get("browser", {})
        environment = signals.get("environment", {})
        
        dnt = self._get_value(browser, "doNotTrack")
        cookie_enabled = self._get_value(browser, "cookieEnabled", True)
        local_storage = self._get_value(environment, "localStorage", True)
        
        score = 0
        indicators = []
        
        if dnt == "1":
            score += 2
            indicators.append("Do Not Track enabled")
        
        if not cookie_enabled:
            score += 2
            indicators.append("Cookies disabled")
        
        if not local_storage:
            score += 1
            indicators.append("LocalStorage blocked")
        
        if score == 0:
            return None
        
        level = "High" if score >= 3 else "Moderate"
        
        return {
            "claim": f"{level} Privacy Awareness",
            "confidence": 0.0,
            "explanation": f"Privacy-conscious behavior detected: {', '.join(indicators)}. This suggests awareness of tracking and data collection practices.",
            "evidence": {
                "doNotTrack": dnt,
                "cookieEnabled": cookie_enabled,
                "localStorage": local_storage,
                "indicators": indicators,
                "score": score,
            },
            "category": "privacy"
        }
    
    def _infer_vpn_usage(self, signals: Dict[str, Any], ip_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Detect VPN/proxy usage"""
        vpn_prob = ip_data.get("vpn_probability", 0.0)
        datacenter = ip_data.get("datacenter", False)
        
        environment = signals.get("environment", {})
        timezone_offset = self._get_value(environment, "timezone.offset")
        timezone_name = self._get_value(environment, "timezone.name")
        
        # Check for timezone/location mismatch
        # (In production, would compare timezone to IP location)
        
        if vpn_prob < 0.3 and not datacenter:
            return None
        
        if vpn_prob >= 0.7 or datacenter:
            claim = "VPN/Proxy Likely"
            explanation = f"IP address shows characteristics of VPN/proxy usage (probability: {vpn_prob:.0%}). "
            if datacenter:
                explanation += "IP is from a datacenter. "
            explanation += f"Organization: {ip_data.get('organization', 'Unknown')}."
        else:
            claim = "VPN/Proxy Possible"
            explanation = f"Some indicators of VPN/proxy usage detected (probability: {vpn_prob:.0%})."
        
        return {
            "claim": claim,
            "confidence": 0.0,
            "explanation": explanation,
            "evidence": {
                "vpn_probability": vpn_prob,
                "datacenter": datacenter,
                "asn": ip_data.get("asn"),
                "organization": ip_data.get("organization"),
            },
            "category": "vpn_detection"
        }
    
    def _infer_fingerprint_uniqueness(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze how unique this browser fingerprint is"""
        browser = signals.get("browser", {})
        device = signals.get("device", {})
        
        # Count unique identifiers
        unique_factors = []
        
        canvas_fp = self._get_value(browser, "canvas.fingerprint")
        if canvas_fp:
            unique_factors.append("Canvas fingerprint")
        
        webgl_fp = self._get_value(browser, "webgl.fingerprint")
        if webgl_fp:
            unique_factors.append("WebGL fingerprint")
        
        audio_fp = self._get_value(browser, "audio.fingerprint")
        if audio_fp:
            unique_factors.append("Audio fingerprint")
        
        fonts_count = self._get_value(browser, "fonts.count", 0)
        if fonts_count > 50:
            unique_factors.append(f"{fonts_count} installed fonts")
        
        plugins_count = self._get_value(browser, "plugins.count", 0)
        if plugins_count > 0:
            unique_factors.append(f"{plugins_count} browser plugins")
        
        screen_width = self._get_value(device, "screen.width")
        screen_height = self._get_value(device, "screen.height")
        if screen_width and screen_height:
            unique_factors.append(f"{screen_width}×{screen_height} screen")
        
        if len(unique_factors) < 3:
            return None
        
        # Estimate uniqueness (simplified)
        uniqueness_score = min(len(unique_factors) * 15, 99)
        
        return {
            "claim": f"Browser Fingerprint is {uniqueness_score}% Unique",
            "confidence": 0.0,
            "explanation": f"Your browser fingerprint combines {len(unique_factors)} unique factors: {', '.join(unique_factors)}. This makes you highly identifiable even without cookies. Estimated uniqueness: 1 in {10 ** (len(unique_factors))} browsers.",
            "evidence": {
                "unique_factors": unique_factors,
                "uniqueness_score": uniqueness_score,
                "canvas_hash": canvas_fp[:16] if canvas_fp else None,
                "webgl_hash": webgl_fp[:16] if webgl_fp else None,
            },
            "category": "fingerprinting"
        }
    
    def _infer_screen_config(self, signals: Dict[str, Any], baselines: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Detailed screen configuration analysis"""
        device = signals.get("device", {})
        
        width = self._get_value(device, "screen.width", 0)
        height = self._get_value(device, "screen.height", 0)
        color_depth = self._get_value(device, "screen.colorDepth", 24)
        pixel_ratio = self._get_value(device, "screen.pixelRatio", 1.0)
        
        if not width or not height:
            return None
        
        # Determine display type
        aspect_ratio = width / height if height > 0 else 0
        display_type = "Unknown"
        
        if width >= 3840 and height >= 2160:
            display_type = "4K/Ultra HD (3840×2160 or higher)"
        elif width >= 2560 and height >= 1440:
            display_type = "2K/QHD (2560×1440)"
        elif width >= 1920 and height >= 1080:
            display_type = "Full HD (1920×1080)"
        elif width >= 1366 and height >= 768:
            display_type = "HD (1366×768)"
        else:
            display_type = f"Custom ({width}×{height})"
        
        # Aspect ratio
        if 1.7 < aspect_ratio < 1.8:
            aspect_name = "16:9 (Standard)"
        elif 1.5 < aspect_ratio < 1.7:
            aspect_name = "16:10"
        elif 2.3 < aspect_ratio < 2.4:
            aspect_name = "21:9 (Ultrawide)"
        elif 3.0 < aspect_ratio < 3.5:
            aspect_name = "32:9 (Super Ultrawide)"
        else:
            aspect_name = f"{aspect_ratio:.2f}:1"
        
        # Retina/HiDPI detection
        retina = ""
        if pixel_ratio >= 2.0:
            retina = " (Retina/HiDPI)"
        
        return {
            "claim": f"Display: {display_type}{retina}",
            "confidence": 0.0,
            "explanation": f"Screen resolution: {width}×{height} pixels ({aspect_name} aspect ratio), {color_depth}-bit color, {pixel_ratio}× pixel density. This exact configuration helps uniquely identify your device.",
            "evidence": {
                "width": width,
                "height": height,
                "display_type": display_type,
                "aspect_ratio": aspect_ratio,
                "aspect_name": aspect_name,
                "color_depth": color_depth,
                "pixel_ratio": pixel_ratio,
                "is_retina": pixel_ratio >= 2.0,
            },
            "category": "hardware_display"
        }
    
    def _infer_economic_indicators(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer economic status from hardware quality"""
        device = signals.get("device", {})
        browser = signals.get("browser", {})
        
        cores = self._get_value(device, "hardware.concurrency", 0)
        memory = self._get_value(device, "hardware.deviceMemory", 0)
        gpu = self._get_value(browser, "webgl.renderer", "")
        
        # Calculate economic score
        score = 0
        indicators = []
        
        if cores >= 16:
            score += 3
            indicators.append(f"{cores}-core CPU (high-end workstation)")
        elif cores >= 8:
            score += 2
            indicators.append(f"{cores}-core CPU (mid-to-high range)")
        
        if memory >= 32:
            score += 3
            indicators.append(f"{memory}GB RAM (professional/enthusiast)")
        elif memory >= 16:
            score += 2
            indicators.append(f"{memory}GB RAM (above average)")
        
        gpu_lower = gpu.lower()
        if any(x in gpu_lower for x in ['rtx 40', 'rtx 50', 'rx 7900', 'a6000']):
            score += 4
            indicators.append(f"Flagship GPU ({gpu})")
        elif any(x in gpu_lower for x in ['rtx 30', 'rx 6900', 'rx 6800']):
            score += 3
            indicators.append(f"High-end GPU ({gpu})")
        elif any(x in gpu_lower for x in ['rtx 20', 'gtx 16']):
            score += 2
            indicators.append(f"Mid-range GPU ({gpu})")
        
        if score < 4:
            return None
        
        # Determine tier
        if score >= 8:
            tier = "High-End Enthusiast/Professional"
            explanation = f"Hardware profile indicates significant investment in computing: {', '.join(indicators)}. This suggests professional work (content creation, development, 3D work) or gaming enthusiast with above-average disposable income."
        elif score >= 6:
            tier = "Above-Average Hardware Investment"
            explanation = f"Above-average hardware configuration: {', '.join(indicators)}. Suggests comfortable income and tech-savvy user who prioritizes computing performance."
        else:
            tier = "Mid-Range Hardware"
            explanation = f"Solid mid-range hardware: {', '.join(indicators)}. Standard configuration for general computing needs."
        
        return {
            "claim": f"Economic Indicator: {tier}",
            "confidence": 0.0,
            "explanation": explanation,
            "evidence": {
                "score": score,
                "indicators": indicators,
                "cpu_cores": cores,
                "ram_gb": memory,
                "gpu": gpu,
            },
            "category": "economic_status"
        }
    
    def _infer_usage_patterns(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Infer usage patterns from various signals"""
        device = signals.get("device", {})
        performance = signals.get("performance", {})
        
        battery_level = self._get_value(device, "battery.level")
        battery_charging = self._get_value(device, "battery.charging")
        uptime = self._get_value(performance, "timing.navigationStart")
        
        patterns = []
        
        if battery_level is not None:
            if battery_charging:
                patterns.append(f"Device plugged in (battery at {battery_level}%)")
            else:
                patterns.append(f"On battery power ({battery_level}%)")
                if battery_level < 20:
                    patterns.append("Low battery - user may be away from power")
        
        cores = self._get_value(device, "hardware.concurrency", 0)
        if cores >= 16:
            patterns.append("Workstation-class hardware - likely professional use")
        
        if len(patterns) == 0:
            return None
        
        return {
            "claim": "Usage Context Detected",
            "confidence": 0.0,
            "explanation": f"Current usage patterns: {'; '.join(patterns)}. These patterns reveal your physical context and usage habits.",
            "evidence": {
                "patterns": patterns,
                "battery_level": battery_level,
                "battery_charging": battery_charging,
            },
            "category": "usage_patterns"
        }
    
    def _infer_browser_ecosystem(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze browser and ecosystem"""
        browser = signals.get("browser", {})
        
        user_agent = self._get_value(browser, "userAgent", "")
        vendor = self._get_value(browser, "vendor", "")
        platform = self._get_value(browser, "platform", "")
        
        # Detect browser
        browser_name = "Unknown"
        browser_engine = "Unknown"
        
        ua_lower = user_agent.lower()
        if "edg" in ua_lower:
            browser_name = "Microsoft Edge"
            browser_engine = "Chromium (Blink)"
        elif "chrome" in ua_lower and "edg" not in ua_lower:
            browser_name = "Google Chrome"
            browser_engine = "Chromium (Blink)"
        elif "firefox" in ua_lower:
            browser_name = "Mozilla Firefox"
            browser_engine = "Gecko"
        elif "safari" in ua_lower and "chrome" not in ua_lower:
            browser_name = "Safari"
            browser_engine = "WebKit"
        
        # Detect OS ecosystem
        ecosystem = "Unknown"
        if "windows" in platform.lower() or "win" in platform.lower():
            ecosystem = "Windows Ecosystem"
        elif "mac" in platform.lower():
            ecosystem = "Apple Ecosystem"
        elif "linux" in platform.lower():
            ecosystem = "Linux Ecosystem"
        
        return {
            "claim": f"Browser: {browser_name} on {ecosystem}",
            "confidence": 0.0,
            "explanation": f"You're using {browser_name} (engine: {browser_engine}) on {ecosystem}. This combination reveals your platform preferences and technical sophistication.",
            "evidence": {
                "browser_name": browser_name,
                "browser_engine": browser_engine,
                "ecosystem": ecosystem,
                "platform": platform,
                "vendor": vendor,
            },
            "category": "browser_info"
        }
    
    def _infer_timezone_analysis(self, signals: Dict[str, Any], ip_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze timezone for location verification"""
        environment = signals.get("environment", {})
        
        tz_name = self._get_value(environment, "timezone.name")
        tz_offset = self._get_value(environment, "timezone.offset")
        
        if not tz_name:
            return None
        
        ip_timezone = ip_data.get("time_zone")
        ip_city = ip_data.get("city", "Unknown")
        ip_country = ip_data.get("country", "Unknown")
        
        # Check for mismatch
        mismatch = False
        if ip_timezone and ip_timezone != tz_name:
            mismatch = True
        
        explanation = f"Browser reports timezone: {tz_name} (UTC{tz_offset/60:+.1f}). "
        if ip_city != "Unknown":
            explanation += f"IP location: {ip_city}, {ip_country}. "
        
        if mismatch:
            explanation += f"⚠️ MISMATCH: IP timezone ({ip_timezone}) differs from browser timezone ({tz_name}). This may indicate VPN usage or travel."
        else:
            explanation += "Timezone matches IP location, confirming geographic position."
        
        return {
            "claim": f"Timezone: {tz_name}",
            "confidence": 0.0,
            "explanation": explanation,
            "evidence": {
                "browser_timezone": tz_name,
                "browser_offset": tz_offset,
                "ip_timezone": ip_timezone,
                "mismatch": mismatch,
            },
            "category": "location_verification"
        }
    
    def _infer_security_posture(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze overall security and privacy posture"""
        browser = signals.get("browser", {})
        environment = signals.get("environment", {})
        network = signals.get("network", {})
        
        security_features = []
        security_score = 0
        
        # Check for security indicators
        dnt = self._get_value(browser, "doNotTrack")
        if dnt == "1":
            security_features.append("Do Not Track enabled")
            security_score += 1
        
        cookies = self._get_value(browser, "cookieEnabled", True)
        if not cookies:
            security_features.append("Cookies blocked")
            security_score += 2
        
        local_storage = self._get_value(environment, "localStorage", True)
        if not local_storage:
            security_features.append("LocalStorage blocked")
            security_score += 1
        
        protocol = self._get_value(network, "protocol", "")
        if protocol in ["h2", "h3"]:
            security_features.append(f"Modern protocol ({protocol})")
            security_score += 1
        
        if security_score == 0:
            posture = "Standard Security"
            explanation = "No special privacy or security measures detected. Using default browser settings."
        elif security_score <= 2:
            posture = "Privacy-Aware"
            explanation = f"Some privacy measures enabled: {', '.join(security_features)}. Shows awareness of tracking."
        else:
            posture = "High Security/Privacy"
            explanation = f"Multiple privacy protections active: {', '.join(security_features)}. Indicates strong privacy consciousness."
        
        return {
            "claim": f"Security Posture: {posture}",
            "confidence": 0.0,
            "explanation": explanation,
            "evidence": {
                "security_features": security_features,
                "security_score": security_score,
                "dnt": dnt,
                "cookies_enabled": cookies,
                "local_storage": local_storage,
            },
            "category": "security"
        }
    
    def _get_value(self, signals_dict: Dict[str, Any], key: str, default: Any = None) -> Any:
        """Safely extract value from signal"""
        signal = signals_dict.get(key, {})
        if isinstance(signal, dict):
            return signal.get("value", default)
        return default
