# Quick Start Guide - OSSTMM Penetration Testing Framework

## 🚀 Installation

```bash
pip install -r requirements.txt
```

## 📋 Running Examples

### Option 1: Interactive Demo
```bash
python quickstart.py
```

### Option 2: Detailed Examples
```bash
python examples.py
```

### Option 3: CLI Usage
```bash
# Create engagement
python main.py create-engagement --engagement-id TEST001 --client "My Company" --hosts 192.168.1.1

# Run network scan
python main.py network-scan --ping-sweep 192.168.1.0/24

# Run app tests
python main.py app-scan --check-headers http://example.com

# Generate report
python main.py generate-report --format html

# View engagement info
python main.py show-engagement
```

## 📁 Project Structure

```
src/osstmm/          → Core OSSTMM framework
src/modules/         → Security testing modules (network, app, physical)
src/reporting/       → Report generation and export
config/              → Configuration settings
logs/                → Application logs
reports/             → Generated assessment reports
tests/               → Unit tests
```

## 📚 Documentation

- **README.md** - Complete documentation
- **PROJECT_SUMMARY.md** - Project overview and features
- **examples.py** - 7 detailed usage examples
- **quickstart.py** - Interactive demonstration

## 🔑 Key Features

✓ OSSTMM framework with 6 testing phases
✓ Network security testing (port scan, service enum, SSL/TLS)
✓ Application security testing (SQL injection, XSS, headers)
✓ Physical security assessments
✓ Professional report generation (HTML, JSON, PDF)
✓ CLI interface for easy command execution
✓ Comprehensive logging and audit trail

## 📊 Usage Example

```python
from src.osstmm.framework import OSSTPTest, Scope, Engagement, TestType, Finding, SeverityLevel

# Create scope
scope = Scope(target_hosts=["192.168.1.1"], test_types=[TestType.NETWORK])

# Create engagement
engagement = Engagement(
    engagement_id="PENTEST-2024-001",
    client_name="ACME Corp",
    start_date="2024-01-15",
    end_date="2024-01-20",
    scope=scope
)

# Add findings
finding = Finding(
    id="VULN-001",
    title="SQL Injection",
    description="SQL injection in login form",
    severity=SeverityLevel.CRITICAL,
    affected_component="Login Module",
    recommendation="Use parameterized queries"
)
engagement.add_finding(finding)

# Generate report
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_formats import HTMLReporter

report_gen = ReportGenerator(engagement)
report_data = report_gen.generate_complete_report()
HTMLReporter.generate(report_data, "reports/assessment.html")
```

## 🎯 OSSTMM Phases

1. **Planning** - Define scope and objectives
2. **Discovery** - Identify systems and services
3. **Enumeration** - Gather detailed information
4. **Vulnerability Analysis** - Identify weaknesses
5. **Exploitation** - Test vulnerabilities
6. **Reporting** - Document findings and recommendations

## ⚠️ Important Notes

- **Only use on authorized targets**
- **Ensure proper permissions before testing**
- **Follow responsible disclosure practices**
- **Review logs for audit trail**

## 📞 Support

For detailed information, see:
- README.md - Full documentation
- examples.py - Usage examples
- PROJECT_SUMMARY.md - Project overview

## 🔄 Next Steps

1. Run `python quickstart.py` to see the framework in action
2. Review `examples.py` for advanced usage patterns
3. Explore `main.py --help` for CLI command options
4. Check generated reports in the `reports/` directory
5. Review logs in `logs/` for execution details

---

**Framework**: OSSTMM (Open Source Security Testing Methodology Manual)
**Version**: 1.0.0
