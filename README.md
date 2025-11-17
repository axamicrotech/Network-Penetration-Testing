# OSSTMM Penetration Testing Framework

A comprehensive Python-based penetration testing application built on the OSSTMM (Open Source Security Testing Methodology Manual) methodology.

## Features

### OSSTMM Framework
- **Structured Testing Phases**: Planning, Discovery, Enumeration, Vulnerability Analysis, Exploitation, Reporting
- **Multiple Test Types**: Network, Application, Physical, Wireless, Social Engineering
- **Comprehensive Scope Management**: Define and track test boundaries
- **Finding Management**: Organize and prioritize vulnerabilities by severity

### Security Testing Modules

#### Network Security Module
- Port scanning and service enumeration
- Network discovery (ping sweep)
- SSL/TLS configuration analysis
- Common vulnerability detection

#### Application Security Module
- SQL Injection testing
- Cross-Site Scripting (XSS) detection
- Authentication mechanism testing
- Session management analysis
- Security header verification

#### Physical Security Module
- Access control assessment
- Surveillance system evaluation
- Environmental control verification
- Data center security assessment
- Social engineering vulnerability testing

### Reporting System
- Executive summaries
- Detailed findings reports
- Scope and methodology documentation
- Prioritized recommendations
- Multiple export formats: HTML, JSON, PDF

## Installation

1. Clone or download the project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
Penetration/
├── src/
│   ├── osstmm/
│   │   ├── __init__.py
│   │   └── framework.py          # Core OSSTMM framework
│   ├── modules/
│   │   ├── __init__.py
│   │   ├── network_security.py   # Network testing module
│   │   ├── application_security.py # Application testing module
│   │   └── physical_security.py  # Physical testing module
│   └── reporting/
│       ├── __init__.py
│       ├── report_generator.py   # Report generation logic
│       └── report_formats.py     # HTML, JSON, PDF reporters
├── config/
│   └── config.py                 # Configuration settings
├── logs/                         # Log files
├── reports/                      # Generated reports
├── tests/                        # Unit tests
├── main.py                       # CLI interface
└── requirements.txt              # Python dependencies
```

## Usage

### Creating an Engagement

```bash
python main.py create-engagement \
  --engagement-id PENTEST001 \
  --client "ACME Corporation" \
  --hosts "192.168.1.1,192.168.1.2" \
  --networks "192.168.1.0/24" \
  --test-types network,application \
  --team "John Doe,Jane Smith" \
  --objective "Security assessment and vulnerability discovery"
```

### Running Network Security Tests

```bash
# Ping sweep
python main.py network-scan --ping-sweep "192.168.1.0/24"

# Port scanning
python main.py network-scan --port-scan 192.168.1.1 --ports "22,80,443,3306"

# Service enumeration
python main.py network-scan --service-enum "192.168.1.1:80"
```

### Running Application Security Tests

```bash
# Test for XSS vulnerabilities
python main.py app-scan --test-xss "http://target.com/search" --parameter "q"

# Check security headers
python main.py app-scan --check-headers "http://target.com"
```

### Running Physical Security Assessment

```bash
python main.py physical-assess --assess-location "Data Center - Building A"
```

### Generating Reports

```bash
# Generate HTML report
python main.py generate-report --format html

# Generate JSON report
python main.py generate-report --format json

# Generate PDF report
python main.py generate-report --format pdf
```

### Viewing Engagement Information

```bash
python main.py show-engagement
```

## OSSTMM Methodology

The framework implements the following OSSTMM phases:

1. **Planning**: Define scope, objectives, and test schedule
2. **Discovery**: Identify live systems and active services
3. **Enumeration**: Detailed information gathering about discovered systems
4. **Vulnerability Analysis**: Identify and analyze security weaknesses
5. **Exploitation**: Attempt to exploit discovered vulnerabilities
6. **Reporting**: Document findings and recommendations

## Security Findings

Findings are categorized by severity:
- **CRITICAL**: Immediate action required
- **HIGH**: Urgent attention needed
- **MEDIUM**: Should be addressed in short term
- **LOW**: Address in long-term planning
- **INFO**: Informational findings

## Report Formats

### HTML Reports
- Professional formatting with styling
- Executive summary with risk rating
- Organized findings by severity
- Printable format

### JSON Reports
- Machine-readable format
- Easy integration with other tools
- Structured data export

### PDF Reports
- Formal document format
- Executive summary
- Complete findings documentation

## Logging

All activities are logged to `logs/penetration_test.log`:
- Test execution details
- Findings discovered
- Report generation
- Error messages

## Example Workflow

```python
from src.osstmm.framework import OSSTPTest, Scope, Engagement, TestType, Finding, SeverityLevel
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_formats import HTMLReporter

# Create scope
scope = Scope(
    target_hosts=["192.168.1.1"],
    target_networks=["192.168.1.0/24"],
    test_types=[TestType.NETWORK, TestType.APPLICATION]
)

# Create engagement
engagement = Engagement(
    engagement_id="PENTEST-2024-001",
    client_name="ACME Corp",
    start_date="2024-01-15",
    end_date="2024-01-20",
    scope=scope
)

# Initialize framework
test = OSSTPTest(engagement)

# Add findings
finding = Finding(
    id="VULN-001",
    title="SQL Injection",
    description="SQL injection vulnerability found in login form",
    severity=SeverityLevel.CRITICAL,
    affected_component="Login Form",
    recommendation="Implement parameterized queries"
)
engagement.add_finding(finding)

# Generate report
report_gen = ReportGenerator(engagement)
report_data = report_gen.generate_complete_report()
HTMLReporter.generate(report_data, "reports/assessment_report.html")
```

## Configuration

Edit `config/config.py` to customize:
- Logging levels
- Network testing timeouts
- Application testing retries
- Severity levels
- Report output directory

## Notes

- Ensure proper authorization before conducting penetration tests
- Use on authorized targets only
- Follow responsible disclosure practices
- Some features may require additional tools installed
- Windows PowerShell is required for certain network operations

## License

This project is provided for authorized security testing purposes only.

## Disclaimer

This tool is intended for authorized security testing on systems you own or have explicit permission to test. Unauthorized access to computer systems is illegal. Users are responsible for ensuring they have proper authorization before using this tool.
