# OSSTMM Penetration Testing Framework - Index

## 🚀 Getting Started

**First Time Users:**
1. Read → [QUICKSTART.md](QUICKSTART.md)
2. Run → `python quickstart.py`
3. Explore → `python examples.py`

**Experienced Users:**
1. Review → [README.md](README.md)
2. Check → [API_REFERENCE.md](API_REFERENCE.md)
3. CLI → `python main.py --help`

---

## 📚 Documentation

| Document | Purpose | Audience |
|----------|---------|----------|
| [README.md](README.md) | Complete guide | Everyone |
| [QUICKSTART.md](QUICKSTART.md) | Quick start | New users |
| [API_REFERENCE.md](API_REFERENCE.md) | API documentation | Developers |
| [DEVELOPMENT.md](DEVELOPMENT.md) | Extension guide | Developers |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Project overview | Project managers |
| [MANIFEST.md](MANIFEST.md) | File listing | Reference |

---

## 💻 Code Locations

### Core Framework
- [src/osstmm/framework.py](src/osstmm/framework.py) - Main framework (400+ lines)

### Testing Modules
- [src/modules/network_security.py](src/modules/network_security.py) - Network tests
- [src/modules/application_security.py](src/modules/application_security.py) - App tests
- [src/modules/physical_security.py](src/modules/physical_security.py) - Physical tests

### Reporting
- [src/reporting/report_generator.py](src/reporting/report_generator.py) - Report generation
- [src/reporting/report_formats.py](src/reporting/report_formats.py) - Export formats

### Interface
- [main.py](main.py) - CLI application (313 lines)
- [quickstart.py](quickstart.py) - Demo script
- [examples.py](examples.py) - Usage examples

---

## 🎯 Quick Commands

### Create Engagement
```bash
python main.py create-engagement \
  --engagement-id PENTEST001 \
  --client "ACME Corp" \
  --hosts 192.168.1.1 \
  --test-types network,application
```

### Run Network Tests
```bash
python main.py network-scan --ping-sweep 192.168.1.0/24
python main.py network-scan --port-scan 192.168.1.1 --ports 22,80,443
```

### Run Application Tests
```bash
python main.py app-scan --test-xss http://target.com/search --parameter q
python main.py app-scan --check-headers http://target.com
```

### Generate Reports
```bash
python main.py generate-report --format html
python main.py generate-report --format json
```

### View Information
```bash
python main.py show-engagement
```

---

## 🧪 Testing

### Run All Tests
```bash
python -m pytest tests/test_framework.py
```

### Run Specific Tests
```bash
python -m pytest tests/test_framework.py::TestOSSTPFramework
python -m pytest tests/test_framework.py::TestNetworkModule
```

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## 🔍 Features Overview

### Testing Capabilities
- **Network**: Port scanning, service enumeration, SSL/TLS analysis
- **Application**: SQL injection, XSS, authentication, headers
- **Physical**: Access control, surveillance, environment, social engineering

### Reporting
- Executive summaries with risk ratings
- Findings organized by severity
- Multiple export formats (HTML, JSON, PDF)
- Prioritized recommendations

### Framework
- 6 OSSTMM phases
- Scope management
- Finding categorization
- Test orchestration

---

## 📋 File Structure

```
Penetration/
├── src/osstmm/              # Core framework
├── src/modules/             # Testing modules
├── src/reporting/           # Report generation
├── config/                  # Configuration
├── tests/                   # Unit tests
├── logs/                    # Application logs
├── reports/                 # Generated reports
├── main.py                  # CLI
├── examples.py              # Examples
├── quickstart.py            # Demo
└── README.md                # Documentation
```

---

## 🔑 Key Classes

### Framework
- `OSSTPTest` - Main framework
- `Engagement` - Test engagement
- `Scope` - Test boundaries
- `Finding` - Vulnerability
- `SecurityTest` - Individual test

### Modules
- `NetworkSecurityModule` - Network testing
- `ApplicationSecurityModule` - App testing
- `PhysicalSecurityModule` - Physical testing

### Reporting
- `ReportGenerator` - Report generation
- `HTMLReporter` - HTML export
- `JSONReporter` - JSON export
- `PDFReporter` - PDF export

---

## 🎓 Learning Path

1. **Beginner**: Run quickstart.py
2. **Intermediate**: Study examples.py
3. **Advanced**: Review framework.py and modules
4. **Expert**: Extend framework in DEVELOPMENT.md

---

## 🆘 Help & Support

### Documentation
- [README.md](README.md) - Comprehensive guide
- [API_REFERENCE.md](API_REFERENCE.md) - API details
- [DEVELOPMENT.md](DEVELOPMENT.md) - Extension guide

### Examples
- [quickstart.py](quickstart.py) - Interactive demo
- [examples.py](examples.py) - 7 detailed examples
- [tests/test_framework.py](tests/test_framework.py) - Test examples

### Configuration
- [config/config.py](config/config.py) - Adjust settings

---

## ⚠️ Important Notes

✓ Only use on authorized targets
✓ Define scope before testing
✓ Review generated reports
✓ Check logs for details
✓ Follow responsible disclosure

---

## 📊 Statistics

- **Total Files**: 24
- **Code Lines**: 2000+
- **Modules**: 6
- **Tests**: 15+
- **Commands**: 6
- **Export Formats**: 3

---

## 🎯 OSSTMM Phases

1. Planning
2. Discovery
3. Enumeration
4. Vulnerability Analysis
5. Exploitation
6. Reporting

---

## 🔄 Workflow

1. Create engagement
2. Define scope
3. Run tests
4. Review findings
5. Generate report
6. Distribute results

---

## 📞 Quick Reference

| Task | Command |
|------|---------|
| Quick start | `python quickstart.py` |
| Examples | `python examples.py` |
| Help | `python main.py --help` |
| Create test | `python main.py create-engagement --help` |
| Network scan | `python main.py network-scan --help` |
| App scan | `python main.py app-scan --help` |
| Generate report | `python main.py generate-report --help` |

---

## 🚀 Ready to Use?

Start with: `python quickstart.py`

Then try: `python main.py create-engagement --help`

---

**Framework**: OSSTMM v1.0.0
**Status**: Production Ready
**Last Updated**: November 16, 2025
