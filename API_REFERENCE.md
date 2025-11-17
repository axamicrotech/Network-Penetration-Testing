"""
API Reference for OSSTMM Penetration Testing Framework
"""

# ============================================================================
# CORE FRAMEWORK - src.osstmm.framework
# ============================================================================

# Phase Enum - Testing phases
Phase.PLANNING
Phase.DISCOVERY
Phase.ENUMERATION
Phase.VULNERABILITY_ANALYSIS
Phase.EXPLOITATION
Phase.REPORTING

# SeverityLevel Enum - Finding severity levels
SeverityLevel.CRITICAL    # 5
SeverityLevel.HIGH        # 4
SeverityLevel.MEDIUM      # 3
SeverityLevel.LOW         # 2
SeverityLevel.INFO        # 1

# TestType Enum - Types of tests
TestType.NETWORK
TestType.APPLICATION
TestType.PHYSICAL
TestType.WIRELESS
TestType.SOCIAL_ENGINEERING

# ============================================================================
# Scope Class - Define testing boundaries
# ============================================================================
scope = Scope(
    target_hosts=['192.168.1.1'],           # List of target IPs/hostnames
    target_networks=['192.168.1.0/24'],     # CIDR networks
    target_applications=['WebApp v1.0'],    # Applications to test
    excluded_hosts=['192.168.1.254'],       # Out-of-scope hosts
    test_types=[TestType.NETWORK],          # Test categories
    start_date='2024-01-15',                # Start date
    end_date='2024-01-20'                   # End date
)

scope.is_in_scope(target)                   # Check if target in scope

# ============================================================================
# Finding Class - Security vulnerabilities
# ============================================================================
finding = Finding(
    id='VULN-001',                          # Unique identifier
    title='SQL Injection',                  # Finding title
    description='Detailed description',     # Full description
    severity=SeverityLevel.CRITICAL,        # Severity level
    affected_component='Login Form',        # Component affected
    recommendation='Use parameterized...',  # Remediation steps
    evidence=['Screen 1', 'Screen 2'],      # Supporting evidence
    cve_references=['CVE-2023-12345']       # CVE references
)

# ============================================================================
# Engagement Class - Test engagement tracking
# ============================================================================
engagement = Engagement(
    engagement_id='PENTEST-001',            # Unique engagement ID
    client_name='ACME Corp',                # Client name
    start_date='2024-01-15',                # Start date
    end_date='2024-01-20',                  # End date
    scope=scope,                            # Scope object
    test_team=['Analyst 1', 'Analyst 2'],   # Team members
    methodology='OSSTMM',                   # Methodology name
    objective='Security assessment',        # Test objective
    findings=[],                            # List of findings
    status='active'                         # Engagement status
)

# Engagement methods
engagement.add_finding(finding)             # Add finding
engagement.get_critical_findings()          # Get critical findings
engagement.get_findings_by_severity(SeverityLevel.HIGH)  # Filter by severity

# ============================================================================
# SecurityTest Class - Individual test representation
# ============================================================================
test = SecurityTest(
    test_id='T001',                         # Test identifier
    test_name='Port Scan',                  # Test name
    phase=Phase.DISCOVERY,                  # Test phase
    test_type=TestType.NETWORK,             # Test type
    target='192.168.1.1',                   # Target
    status='pending',                       # Status
    results={},                             # Test results
    executed_timestamp=None                 # Execution time
)

# Test methods
test.execute()                              # Execute test
test.mark_complete()                        # Mark as complete

# ============================================================================
# OSSTPTest Class - Main framework
# ============================================================================
framework = OSSTPTest(engagement)           # Initialize framework

# Framework methods
framework.add_test(test)                    # Add test to suite
framework.move_to_phase(Phase.DISCOVERY)    # Change phase
framework.get_tests_by_phase(Phase.DISCOVERY)  # Get phase tests
framework.execute_phase(Phase.DISCOVERY)    # Execute all phase tests
framework.get_statistics()                  # Get stats dictionary

# ============================================================================
# NETWORK SECURITY MODULE - src.modules.network_security
# ============================================================================

from src.modules.network_security import NetworkSecurityModule

net_module = NetworkSecurityModule()

# Methods
net_module.port_scan(
    target='192.168.1.1',
    ports=[22, 80, 443, 3306]
)
# Returns: {'target': '...', 'open_ports': [...], 'closed_ports': [...], 'filtered_ports': [...]}

net_module.ping_sweep(network='192.168.1.0/24')
# Returns: List of live IPs

net_module.service_enumeration(target='192.168.1.1', port=80)
# Returns: {'target': '...', 'port': 80, 'service': 'HTTP', 'version': '...', 'banner': '...'}

net_module.check_ssl_tls(target='example.com', port=443)
# Returns: {'target': '...', 'ssl_enabled': True, 'certificate_info': {...}, 'vulnerabilities': [...]}

net_module.common_vulnerability_check(target='192.168.1.1')
# Returns: {'target': '...', 'vulnerabilities': [...]}

# ============================================================================
# APPLICATION SECURITY MODULE - src.modules.application_security
# ============================================================================

from src.modules.application_security import ApplicationSecurityModule

app_module = ApplicationSecurityModule()

# Methods
app_module.test_sql_injection(url='http://target.com/login', parameter='username')
# Returns: {'url': '...', 'parameter': '...', 'vulnerable': True/False, 'payloads_tested': [...]}

app_module.test_xss(url='http://target.com/search', parameter='q')
# Returns: {'url': '...', 'parameter': '...', 'vulnerable': True/False, 'payloads_tested': [...]}

app_module.test_authentication(url='http://target.com/login', credentials={'username': 'admin', 'password': 'admin'})
# Returns: {'url': '...', 'authentication_tested': True, 'default_credentials_found': True/False, 'findings': [...]}

app_module.test_session_management(url='http://target.com')
# Returns: {'url': '...', 'secure_cookies': True/False, 'httponly_flag': True/False, 'samesite_attribute': True/False, 'findings': [...]}

app_module.check_headers(url='http://target.com')
# Returns: {'url': '...', 'present_headers': [...], 'missing_headers': [...], 'findings': [...]}

# ============================================================================
# PHYSICAL SECURITY MODULE - src.modules.physical_security
# ============================================================================

from src.modules.physical_security import PhysicalSecurityModule

phys_module = PhysicalSecurityModule()

# Methods
phys_module.assess_access_control(location='Building A')
# Returns: {'location': '...', 'findings': [...], 'recommendations': [...]}

phys_module.assess_surveillance(location='Building A')
# Returns: {'location': '...', 'findings': [...], 'camera_coverage': {...}, 'recommendations': [...]}

phys_module.assess_environmental_controls(location='Building A')
# Returns: {'location': '...', 'findings': [...], 'recommendations': [...]}

phys_module.assess_data_center_security(location='Data Center')
# Returns: {'location': '...', 'server_room_access': {...}, 'cable_management': {...}, 'findings': [...]}

phys_module.social_engineering_assessment(target_location='Building A')
# Returns: {'location': '...', 'findings': [...], 'recommendations': [...]}

# ============================================================================
# REPORTING MODULE - src.reporting.report_generator
# ============================================================================

from src.reporting.report_generator import ReportGenerator

report_gen = ReportGenerator(engagement)

# Methods
report_gen.generate_executive_summary()
# Returns: Dictionary with executive summary

report_gen.generate_findings_report()
# Returns: Dictionary with findings organized by severity

report_gen.generate_scope_report()
# Returns: Dictionary with scope details

report_gen.generate_methodology_report()
# Returns: Dictionary with methodology information

report_gen.generate_recommendations_report()
# Returns: Dictionary with recommendations by priority

report_gen.generate_complete_report()
# Returns: Complete report dictionary with all sections

# ============================================================================
# REPORT FORMATS - src.reporting.report_formats
# ============================================================================

from src.reporting.report_formats import HTMLReporter, JSONReporter, PDFReporter

# HTML Report
HTMLReporter.generate(report_data, 'reports/assessment.html')

# JSON Report
JSONReporter.generate(report_data, 'reports/assessment.json')

# PDF Report (requires reportlab)
PDFReporter.generate(report_data, 'reports/assessment.pdf')

# ============================================================================
# COMMAND LINE INTERFACE - main.py
# ============================================================================

# Usage:
# python main.py <command> [options]

# Commands:
# 1. create-engagement
#    --engagement-id ID --client NAME [--hosts HOSTS] [--networks NETWORKS]
#    [--applications APPS] [--test-types TYPES] [--team TEAM] [--objective OBJ]

# 2. network-scan
#    [--ping-sweep NETWORK] [--port-scan HOST] [--ports PORTS]
#    [--service-enum HOST:PORT]

# 3. app-scan
#    [--test-xss URL] [--test-sql URL] [--check-headers URL]
#    [--parameter PARAM]

# 4. physical-assess
#    [--assess-location LOCATION]

# 5. generate-report
#    [--format {html|json|pdf}]

# 6. show-engagement
#    (no additional arguments)

# ============================================================================
# COMMON WORKFLOWS
# ============================================================================

# Workflow 1: Basic Assessment
from src.osstmm.framework import *

scope = Scope(target_hosts=['192.168.1.1'], test_types=[TestType.NETWORK])
engagement = Engagement('TEST-001', 'Client', '2024-01-15', '2024-01-20', scope)
framework = OSSTPTest(engagement)

# Add finding
finding = Finding('V1', 'Title', 'Desc', SeverityLevel.HIGH, 'Component', 'Recommendation')
engagement.add_finding(finding)

# Generate report
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_formats import HTMLReporter
report_gen = ReportGenerator(engagement)
report_data = report_gen.generate_complete_report()
HTMLReporter.generate(report_data, 'reports/assessment.html')

# ============================================================================
# CONFIGURATION - config/config.py
# ============================================================================

# Customizable settings:
LOGGING_LEVEL = "INFO"
LOG_FILE = "logs/penetration_test.log"
NETWORK_TIMEOUT = 5
PORT_SCAN_TIMEOUT = 2
COMMON_PORTS = [21, 22, 23, 25, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080, 8443]
APP_TEST_TIMEOUT = 10
MAX_RETRIES = 3
REPORT_FORMATS = ["HTML", "JSON", "PDF"]
REPORT_OUTPUT_DIR = "reports"

# ============================================================================
# LOGGING
# ============================================================================

import logging

logger = logging.getLogger(__name__)
logger.info("Information message")
logger.warning("Warning message")
logger.error("Error message")

# Logs are written to: logs/penetration_test.log

# ============================================================================
# RETURN VALUE EXAMPLES
# ============================================================================

# Port scan result
{
    'target': '192.168.1.1',
    'open_ports': [22, 80, 443],
    'closed_ports': [3306],
    'filtered_ports': []
}

# Finding
{
    'id': 'VULN-001',
    'title': 'SQL Injection',
    'description': 'Found in login form',
    'severity': SeverityLevel.CRITICAL,
    'affected_component': 'Login Module',
    'recommendation': 'Use parameterized queries',
    'evidence': ['Screenshot 1'],
    'cve_references': ['CVE-2023-12345']
}

# Statistics
{
    'total_tests': 10,
    'completed_tests': 5,
    'pending_tests': 5,
    'total_findings': 8,
    'critical_findings': 2
}

# ============================================================================
# END OF API REFERENCE
# ============================================================================
