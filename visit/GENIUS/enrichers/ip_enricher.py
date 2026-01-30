"""
IP Enricher
Enriches signals with IP-based geolocation, ASN, and ISP information

Uses MaxMind GeoLite2 databases (free) for:
- Country, region, city
- Latitude/longitude
- ASN (Autonomous System Number)
- ISP/Organization name

This reveals:
- Geographic location (city-level)
- Internet service provider
- Whether IP is from datacenter/VPN/proxy
- Network infrastructure characteristics
"""

import logging
from typing import Dict, Any, Optional
from ipaddress import ip_address, IPv4Address, IPv6Address
import json
from pathlib import Path

logger = logging.getLogger(__name__)

class IPEnricher:
    """
    Enriches signals with IP-based information
    
    In production, this would use MaxMind GeoLite2 databases.
    For now, we'll use a simplified approach with fallbacks.
    """
    
    def __init__(self, geoip_db_path: Optional[str] = None):
        """
        Initialize IP enricher
        
        Args:
            geoip_db_path: Path to MaxMind GeoLite2 database directory
        """
        self.geoip_db_path = geoip_db_path
        self.geoip_reader = None
        self.asn_reader = None
        
        # Try to initialize GeoIP readers
        self._init_geoip()
        
        # Load known datacenter/VPN ranges (simplified)
        self.datacenter_asns = self._load_datacenter_asns()
        self.vpn_indicators = self._load_vpn_indicators()
    
    def _init_geoip(self):
        """Initialize GeoIP database readers"""
        try:
            import geoip2.database
            
            if self.geoip_db_path:
                city_db = Path(self.geoip_db_path) / "GeoLite2-City.mmdb"
                asn_db = Path(self.geoip_db_path) / "GeoLite2-ASN.mmdb"
                
                if city_db.exists():
                    self.geoip_reader = geoip2.database.Reader(str(city_db))
                    logger.info("GeoIP City database loaded")
                
                if asn_db.exists():
                    self.asn_reader = geoip2.database.Reader(str(asn_db))
                    logger.info("GeoIP ASN database loaded")
            
            if not self.geoip_reader:
                logger.warning("GeoIP databases not found. Using fallback mode.")
                logger.info("Download GeoLite2 from: https://dev.maxmind.com/geoip/geolite2-free-geolocation-data")
                
        except ImportError:
            logger.warning("geoip2 library not installed. Install with: pip install geoip2")
        except Exception as e:
            logger.error(f"Failed to initialize GeoIP: {e}")
    
    def _load_datacenter_asns(self) -> set:
        """
        Load known datacenter ASNs
        
        These ASNs are commonly used by cloud providers, VPNs, and proxies.
        In production, this would be a comprehensive database.
        """
        # Major cloud providers and datacenters
        return {
            15169,  # Google Cloud
            16509,  # Amazon AWS
            8075,   # Microsoft Azure
            13335,  # Cloudflare
            14061,  # DigitalOcean
            20473,  # Choopa (Vultr)
            16276,  # OVH
            24940,  # Hetzner
            # Add more as needed
        }
    
    def _load_vpn_indicators(self) -> Dict[str, list]:
        """
        Load VPN/proxy indicators
        
        Returns patterns that indicate VPN/proxy usage
        """
        return {
            "isp_keywords": [
                "vpn", "proxy", "hosting", "datacenter", "cloud",
                "virtual", "server", "vps", "dedicated"
            ],
            "org_keywords": [
                "vpn", "proxy", "anonymizer", "privacy"
            ]
        }
    
    def enrich(self, signals: Dict[str, Any], client_ip: str) -> Dict[str, Any]:
        """
        Enrich signals with IP-based information
        
        Args:
            signals: Normalized signals from trapbox
            client_ip: Client IP address
            
        Returns:
            Enriched data structure with IP information
        """
        logger.debug(f"Enriching signals for IP: {client_ip}")
        
        # Build enriched data structure
        enriched = {
            "signals": signals,
            "ip": self._enrich_ip(client_ip),
            "baselines": self._load_baselines(),
            "metadata": {
                "enrichment_timestamp": self._get_timestamp(),
                "enricher_version": "1.0.0"
            }
        }
        
        return enriched
    
    def _enrich_ip(self, client_ip: str) -> Dict[str, Any]:
        """
        Extract all possible information from IP address
        
        Returns:
            Dictionary with IP enrichment data
        """
        ip_data = {
            "address": client_ip,
            "type": self._get_ip_type(client_ip),
            "version": 6 if ':' in client_ip else 4,
        }
        
        # Skip enrichment for local/private IPs
        if self._is_private_ip(client_ip):
            ip_data["private"] = True
            ip_data["location"] = "Local/Private Network"
            ip_data["country"] = "Local"
            ip_data["city"] = "Private Network"
            ip_data["organization"] = "Private Network"
            ip_data["asn"] = 0
            return ip_data
        
        # GeoIP lookup
        geo_data = self._lookup_geoip(client_ip)
        if geo_data:
            ip_data.update(geo_data)
        
        # ASN lookup
        asn_data = self._lookup_asn(client_ip)
        if asn_data:
            ip_data.update(asn_data)
        
        # VPN/Proxy detection
        ip_data["vpn_probability"] = self._detect_vpn(ip_data)
        ip_data["datacenter"] = self._is_datacenter(ip_data)
        
        # Additional analysis
        ip_data["reverse_dns"] = self._lookup_reverse_dns(client_ip)
        ip_data["connection_type"] = self._infer_connection_type(ip_data)
        ip_data["threat_level"] = self._assess_threat_level(ip_data)
        
        return ip_data
    
    def _get_ip_type(self, ip_str: str) -> str:
        """Determine if IP is IPv4 or IPv6"""
        try:
            ip = ip_address(ip_str)
            return "IPv6" if isinstance(ip, IPv6Address) else "IPv4"
        except:
            return "Unknown"
    
    def _is_private_ip(self, ip_str: str) -> bool:
        """Check if IP is private/local"""
        try:
            ip = ip_address(ip_str)
            return ip.is_private or ip.is_loopback or ip.is_link_local
        except:
            return False
    
    def _lookup_geoip(self, client_ip: str) -> Optional[Dict[str, Any]]:
        """
        Lookup geographic information for IP
        
        Returns city, region, country, coordinates
        """
        if not self.geoip_reader:
            # Fallback mode - return placeholder
            return {
                "country": "Unknown",
                "country_code": "XX",
                "region": "Unknown",
                "city": "Unknown",
                "latitude": 0.0,
                "longitude": 0.0,
                "accuracy_radius": 1000,
                "note": "GeoIP database not available"
            }
        
        try:
            response = self.geoip_reader.city(client_ip)
            
            return {
                "country": response.country.name or "Unknown",
                "country_code": response.country.iso_code or "XX",
                "region": response.subdivisions.most_specific.name if response.subdivisions else "Unknown",
                "city": response.city.name or "Unknown",
                "postal_code": response.postal.code,
                "latitude": response.location.latitude,
                "longitude": response.location.longitude,
                "accuracy_radius": response.location.accuracy_radius,
                "time_zone": response.location.time_zone,
            }
        except Exception as e:
            logger.warning(f"GeoIP lookup failed for {client_ip}: {e}")
            return None
    
    def _lookup_asn(self, client_ip: str) -> Optional[Dict[str, Any]]:
        """
        Lookup ASN (Autonomous System Number) information
        
        Returns ASN number, organization name, network
        """
        if not self.asn_reader:
            # Fallback mode
            return {
                "asn": 0,
                "organization": "Unknown",
                "network": "Unknown",
                "note": "ASN database not available"
            }
        
        try:
            response = self.asn_reader.asn(client_ip)
            
            return {
                "asn": response.autonomous_system_number,
                "organization": response.autonomous_system_organization,
                "network": response.network,
            }
        except Exception as e:
            logger.warning(f"ASN lookup failed for {client_ip}: {e}")
            return None
    
    def _detect_vpn(self, ip_data: Dict[str, Any]) -> float:
        """
        Detect VPN/Proxy probability
        
        Returns probability score 0.0-1.0
        """
        score = 0.0
        
        # Check if ASN is known datacenter
        asn = ip_data.get("asn", 0)
        if asn in self.datacenter_asns:
            score += 0.4
        
        # Check organization name for VPN keywords
        org = ip_data.get("organization", "").lower()
        for keyword in self.vpn_indicators["org_keywords"]:
            if keyword in org:
                score += 0.3
                break
        
        # Check ISP name for hosting/datacenter keywords
        for keyword in self.vpn_indicators["isp_keywords"]:
            if keyword in org:
                score += 0.2
                break
        
        return min(score, 1.0)
    
    def _is_datacenter(self, ip_data: Dict[str, Any]) -> bool:
        """Check if IP is from a datacenter"""
        asn = ip_data.get("asn", 0)
        return asn in self.datacenter_asns
    
    def _load_baselines(self) -> Dict[str, Any]:
        """
        Load baseline statistics for comparison
        
        In production, these would come from a database of historical data.
        For now, we use reasonable defaults.
        """
        return {
            # Screen resolution baselines (percentiles)
            "screen_width": {
                "p10": 1280,
                "p25": 1366,
                "p50": 1920,
                "p75": 2560,
                "p90": 3840,
            },
            "screen_height": {
                "p10": 720,
                "p25": 768,
                "p50": 1080,
                "p75": 1440,
                "p90": 2160,
            },
            # Network RTT baselines (ms)
            "rtt": {
                "p10": 10,
                "p25": 20,
                "p50": 50,
                "p75": 100,
                "p90": 200,
            },
            # CPU cores baselines
            "cpu_cores": {
                "p10": 2,
                "p25": 4,
                "p50": 8,
                "p75": 12,
                "p90": 16,
            },
            # Memory baselines (GB)
            "memory_gb": {
                "p10": 4,
                "p25": 8,
                "p50": 16,
                "p75": 32,
                "p90": 64,
            },
        }
    
    def _lookup_reverse_dns(self, client_ip: str) -> Optional[str]:
        """
        Perform reverse DNS lookup
        
        Returns hostname if available
        """
        try:
            import socket
            hostname, _, _ = socket.gethostbyaddr(client_ip)
            return hostname
        except:
            return None
    
    def _infer_connection_type(self, ip_data: Dict[str, Any]) -> str:
        """
        Infer connection type from IP data
        
        Returns: residential, business, mobile, datacenter, etc.
        """
        org = ip_data.get("organization", "").lower()
        asn = ip_data.get("asn", 0)
        
        # Check for mobile carriers
        mobile_keywords = ["mobile", "wireless", "cellular", "t-mobile", "verizon", "at&t", "vodafone"]
        if any(kw in org for kw in mobile_keywords):
            return "Mobile/Cellular"
        
        # Check for datacenters
        if asn in self.datacenter_asns:
            return "Datacenter/Cloud"
        
        # Check for business
        business_keywords = ["business", "corporate", "enterprise", "fiber"]
        if any(kw in org for kw in business_keywords):
            return "Business/Enterprise"
        
        # Check for educational
        if "university" in org or "education" in org or "school" in org:
            return "Educational"
        
        # Check for government
        if "government" in org or "gov" in org or "military" in org:
            return "Government"
        
        # Default to residential
        return "Residential/Consumer"
    
    def _assess_threat_level(self, ip_data: Dict[str, Any]) -> str:
        """
        Assess potential threat level
        
        Returns: clean, low, medium, high
        """
        # This is a simplified assessment
        # In production, would check against threat intelligence feeds
        
        vpn_prob = ip_data.get("vpn_probability", 0.0)
        datacenter = ip_data.get("datacenter", False)
        
        if datacenter and vpn_prob > 0.7:
            return "Medium"  # Could be VPN/proxy for privacy or malicious purposes
        elif vpn_prob > 0.5:
            return "Low"  # Some anonymization detected
        else:
            return "Clean"  # Normal residential/business IP
    
    def _get_timestamp(self) -> int:
        """Get current timestamp in milliseconds"""
        import time
        return int(time.time() * 1000)
    
    def close(self):
        """Close database readers"""
        if self.geoip_reader:
            self.geoip_reader.close()
        if self.asn_reader:
            self.asn_reader.close()
