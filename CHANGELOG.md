# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-30

### Added
- Initial release of uR2NULL educational browser fingerprinting demo
- **trapbox**: Client-side signal collector (HTML/JS)
  - Collects 100+ signals from legitimate browser APIs
  - Modern UI with Tailwind CSS
  - Tabbed interface: Overview, Inferences, Evidence, Raw Signals
  - Real-time progress tracking
  - Educational warning banner
- **GENIUS**: Server-side inference engine (Python/FastAPI)
  - Modular architecture with enrichers and inference engine
  - IP enrichment with GeoIP support
  - Statistical inference with confidence scoring
  - 15+ inference categories
  - Production-ready with logging and metrics
- **Documentation**:
  - README.md with strong educational warnings
  - QUICKSTART.md for easy setup
  - SIGNALS_EXPLAINED.md detailing privacy implications
  - PROJECT_OVERVIEW.md with technical architecture
  - DEPLOYMENT.md for production deployment
  - CONTRIBUTING.md with ethical guidelines
  - SECURITY.md with responsible disclosure policy
  - CODE_OF_CONDUCT.md for community standards
- **Features**:
  - Canvas, WebGL, and Audio fingerprinting
  - Hardware detection (CPU, GPU, RAM, screen)
  - Network analysis (connection type, timing, RTT)
  - Browser ecosystem detection
  - Privacy awareness scoring
  - VPN/Proxy detection
  - Economic indicator inference
  - Timezone analysis
  - Security posture assessment
  - Browser fingerprint uniqueness calculation
- MIT License
- Comprehensive .gitignore

### Design Principles
- **Transparency First**: All collection is visible and documented
- **Educational Focus**: Designed to teach, not exploit
- **Privacy Respect**: No data storage or persistence
- **Statistical Inference**: Probabilistic claims with confidence scores
- **Honest Reporting**: Uses only real collected data, no hardcoded predictions

### Security
- No data persistence
- No cross-session tracking
- No third-party data sharing
- CORS restrictions
- Input validation and sanitization
- Rate limiting support

### Browser Support
- Chrome/Edge (Chromium) - Full support
- Firefox - Full support
- Safari - Partial support (some APIs limited)
- Mobile browsers - Basic support

---

## Future Releases

See [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) for planned features and roadmap.

### Planned for Future Versions
- [ ] Machine learning-based inference improvements
- [ ] More sophisticated VPN detection
- [ ] Browser extension detection
- [ ] Font enumeration enhancements
- [ ] WebRTC leak detection
- [ ] Automated testing suite
- [ ] Docker containerization
- [ ] API rate limiting
- [ ] Metrics dashboard
- [ ] Multi-language support

---

**Note**: This project is for educational purposes only. All changes must maintain the educational and transparent nature of the project.
