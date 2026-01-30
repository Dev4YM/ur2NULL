# Contributing to uR2NULL

First off, thank you for considering contributing to uR2NULL! This project aims to educate users about browser fingerprinting and privacy implications through transparent demonstration.

## ⚠️ Important Notice

**This project is for EDUCATIONAL PURPOSES ONLY.** By contributing, you agree that:

- Your contributions will be used solely for educational and research purposes
- You will not contribute code intended for malicious tracking or privacy invasion
- You understand the ethical implications of browser fingerprinting technology
- You will follow responsible disclosure practices

## Code of Conduct

### Our Standards

- **Transparency First**: All fingerprinting techniques must be clearly documented
- **Educational Focus**: Code should teach, not exploit
- **Privacy Respect**: Never collect or store personal data
- **Responsible Research**: Follow ethical guidelines for privacy research

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title** and description
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Browser/OS information**
- **Screenshots** if applicable

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When suggesting an enhancement:

- Use a clear, descriptive title
- Provide detailed explanation of the proposed functionality
- Explain why this enhancement would be useful
- Include examples if possible

### Pull Requests

1. **Fork the repo** and create your branch from `main`
2. **Follow the code style** of the project
3. **Add tests** if applicable
4. **Update documentation** for any changed functionality
5. **Ensure all tests pass**
6. **Write clear commit messages**

#### Pull Request Guidelines

- Keep PRs focused on a single feature/fix
- Include relevant issue numbers in PR description
- Update README.md if needed
- Add comments for complex logic
- Follow existing code patterns

## Development Setup

### Prerequisites

- Python 3.9+
- Node.js (for any frontend tooling)
- Git

### Setup Steps

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ur2NULL.git
cd ur2NULL

# Set up GENIUS backend
cd visit/GENIUS
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run development server
python main.py
```

### Project Structure

```
ur2NULL/
├── visit/
│   ├── trapbox/          # Client-side collector (HTML/JS)
│   │   ├── index.html    # Main page
│   │   ├── collector.js  # Signal collection
│   │   └── ui.js         # UI rendering
│   └── GENIUS/           # Server-side inference engine
│       ├── main.py       # FastAPI app
│       ├── enrichers/    # Signal enrichment
│       ├── inference/    # Inference logic
│       └── utils/        # Utilities
├── README.md
├── QUICKSTART.md
└── DEPLOYMENT.md
```

## Coding Standards

### Python (GENIUS Backend)

- Follow PEP 8 style guide
- Use type hints where possible
- Add docstrings for all functions/classes
- Keep functions focused and small
- Use meaningful variable names

```python
def infer_device_type(signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Infer device type from collected signals.
    
    Args:
        signals: Dictionary of collected browser signals
        
    Returns:
        Inference dictionary with claim, confidence, and evidence
    """
    # Implementation
```

### JavaScript (trapbox Client)

- Use modern ES6+ syntax
- Add JSDoc comments for functions
- Keep functions pure when possible
- Use descriptive variable names
- Avoid global variables

```javascript
/**
 * Collect device hardware signals
 * @returns {void}
 */
function collectDevice() {
    // Implementation
}
```

## Adding New Signals

When adding new browser signals to collect:

1. **Document the signal** in `SIGNALS_EXPLAINED.md`
2. **Add collection logic** in `collector.js`
3. **Update inference engine** in `inference/engine.py` if needed
4. **Test across browsers** (Chrome, Firefox, Safari, Edge)
5. **Note privacy implications** in documentation

### Example: Adding a New Signal

```javascript
// In collector.js
function collectNewSignal() {
    addSignal('category', 'signal.name', navigator.newAPI, {
        description: 'What this reveals',
        privacy_risk: 'high/medium/low'
    });
}
```

## Adding New Inferences

When adding inference logic:

1. **Create inference method** in `inference/engine.py`
2. **Return proper format**: `{claim, confidence, explanation, evidence, category}`
3. **Use real data only** - no hardcoded predictions
4. **Add confidence scoring** logic
5. **Document the reasoning** in explanations

### Example: Adding New Inference

```python
def _infer_new_characteristic(self, signals: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Infer new characteristic from signals"""
    value = self._get_value(signals.get("category", {}), "signal.name")
    
    if not value:
        return None
    
    return {
        "claim": "Characteristic Name",
        "confidence": 0.0,  # Scored later
        "explanation": f"Based on {value}, we can infer...",
        "evidence": {"signal_name": value},
        "category": "category_name"
    }
```

## Testing

### Manual Testing

1. Test in multiple browsers (Chrome, Firefox, Safari, Edge)
2. Test on different devices (desktop, mobile, tablet)
3. Test with privacy extensions enabled
4. Verify all signals are collected correctly
5. Check inference accuracy

### Automated Testing

```bash
# Run backend tests (when implemented)
cd visit/GENIUS
pytest

# Check code style
flake8 .
black --check .
```

## Documentation

- Update README.md for user-facing changes
- Update technical docs for architecture changes
- Add inline comments for complex logic
- Keep SIGNALS_EXPLAINED.md current
- Update DEPLOYMENT.md for infrastructure changes

## Ethical Guidelines

### DO:
- ✅ Document all fingerprinting techniques transparently
- ✅ Educate users about privacy implications
- ✅ Use collected data only for demonstration
- ✅ Provide clear opt-out mechanisms
- ✅ Follow responsible disclosure for vulnerabilities

### DON'T:
- ❌ Store or persist user data
- ❌ Track users across sessions
- ❌ Share data with third parties
- ❌ Use for malicious purposes
- ❌ Exploit browser vulnerabilities

## Questions?

Feel free to open an issue with the `question` label, or reach out to the maintainers.

## Recognition

Contributors will be recognized in the project README. Significant contributions may be highlighted in release notes.

---

**Remember**: This project exists to educate and raise awareness about browser fingerprinting. All contributions should align with this educational mission and respect user privacy.
