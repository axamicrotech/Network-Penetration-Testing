"""
Example usage of the OSSTMM Penetration Testing Framework
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from src.osstmm.framework import (
    OSSTPTest, Scope, Engagement, SecurityTest, Phase, TestType, Finding, SeverityLevel
)
from src.modules.network_security import NetworkSecurityModule
from src.modules.application_security import ApplicationSecurityModule
from src.modules.physical_security import PhysicalSecurityModule
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_formats import HTMLReporter, JSONReporter


def example_1_basic_engagement():
    """Example 1: Create and manage a basic engagement"""
    print("=" * 60)
    print("Example 1: Basic Engagement Setup")
    print("=" * 60)
    
    # Define scope
    scope = Scope(
        target_hosts=["192.168.1.1", "192.168.1.2"],
        target_networks=["192.168.1.0/24"],
        test_types=[TestType.NETWORK, TestType.APPLICATION]
    )
    
    # Create engagement
    engagement = Engagement(
        engagement_id="PENTEST-2024-001",
        client_name="ACME Corporation",
        start_date="2024-01-15",
        end_date="2024-01-20",
        scope=scope,
        test_team=["John Doe", "Jane Smith"],
        objective="Comprehensive security assessment"
    )
    
    # Initialize framework
    framework = OSSTPTest(engagement)
    
    print(f"Engagement ID: {engagement.engagement_id}")
    print(f"Client: {engagement.client_name}")
    print(f"Target Hosts: {scope.target_hosts}")
    print(f"Test Team: {engagement.test_team}")
    print(f"Status: {engagement.status}")
    print()


def example_2_add_findings():
    """Example 2: Add findings to engagement"""
    print("=" * 60)
    print("Example 2: Adding Security Findings")
    print("=" * 60)
    
    scope = Scope(target_hosts=["192.168.1.1"])
    engagement = Engagement(
        engagement_id="PENTEST-2024-002",
        client_name="ACME Corporation",
        start_date="2024-01-15",
        end_date="2024-01-20",
        scope=scope
    )
    
    # Add critical finding
    finding1 = Finding(
        id="VULN-001",
        title="SQL Injection in Login Form",
        description="SQL injection vulnerability discovered in the login form parameter",
        severity=SeverityLevel.CRITICAL,
        affected_component="Login Form",
        recommendation="Implement parameterized queries and input validation",
        cve_references=["CVE-2023-1234"]
    )
    engagement.add_finding(finding1)
    
    # Add high severity finding
    finding2 = Finding(
        id="VULN-002",
        title="Weak Password Policy",
        description="System allows passwords with minimum 4 characters",
        severity=SeverityLevel.HIGH,
        affected_component="User Authentication",
        recommendation="Enforce minimum 12 character passwords with complexity requirements"
    )
    engagement.add_finding(finding2)
    
    # Add medium severity finding
    finding3 = Finding(
        id="VULN-003",
        title="Missing Security Headers",
        description="HTTP security headers not properly configured",
        severity=SeverityLevel.MEDIUM,
        affected_component="Web Server",
        recommendation="Implement Content-Security-Policy, X-Frame-Options, and other security headers"
    )
    engagement.add_finding(finding3)
    
    print(f"Total Findings: {len(engagement.findings)}")
    print(f"Critical Findings: {len(engagement.get_critical_findings())}")
    print(f"High Severity Findings: {len(engagement.get_findings_by_severity(SeverityLevel.HIGH))}")
    print(f"Medium Severity Findings: {len(engagement.get_findings_by_severity(SeverityLevel.MEDIUM))}")
    print()
    
    for finding in engagement.findings:
        print(f"  [{finding.severity.name}] {finding.title}")
    print()


def example_3_network_testing():
    """Example 3: Network security testing"""
    print("=" * 60)
    print("Example 3: Network Security Testing")
    print("=" * 60)
    
    network_module = NetworkSecurityModule()
    
    # Port scanning example
    print("[*] Port Scanning Example")
    results = network_module.port_scan("192.168.1.1", [22, 80, 443, 3306])
    print(f"    Open Ports: {results['open_ports']}")
    print(f"    Closed Ports: {results['closed_ports']}")
    print()
    
    # Service enumeration example
    print("[*] Service Enumeration Example")
    service_info = network_module.service_enumeration("192.168.1.1", 80)
    print(f"    Service: {service_info['service']}")
    print(f"    Port: {service_info['port']}")
    print()
    
    # SSL/TLS check example
    print("[*] SSL/TLS Configuration Check")
    ssl_info = network_module.check_ssl_tls("example.com", 443)
    print(f"    SSL Enabled: {ssl_info['ssl_enabled']}")
    print()


def example_4_application_testing():
    """Example 4: Application security testing"""
    print("=" * 60)
    print("Example 4: Application Security Testing")
    print("=" * 60)
    
    app_module = ApplicationSecurityModule()
    
    # Security header check
    print("[*] Security Header Check")
    headers_result = app_module.check_headers("http://example.com")
    print(f"    Present Headers: {headers_result['present_headers']}")
    print(f"    Missing Headers: {headers_result['missing_headers']}")
    print()
    
    # Session management check
    print("[*] Session Management Check")
    session_result = app_module.test_session_management("http://example.com")
    print(f"    Secure Cookies: {session_result['secure_cookies']}")
    print(f"    HttpOnly Flag: {session_result['httponly_flag']}")
    print(f"    Findings: {session_result['findings']}")
    print()


def example_5_physical_security():
    """Example 5: Physical security assessment"""
    print("=" * 60)
    print("Example 5: Physical Security Assessment")
    print("=" * 60)
    
    physical_module = PhysicalSecurityModule()
    
    # Access control assessment
    print("[*] Access Control Assessment")
    access_result = physical_module.assess_access_control("Building A - Data Center")
    print(f"    Items Checked: {len(access_result['findings'])}")
    print()
    
    # Surveillance assessment
    print("[*] Surveillance Assessment")
    surveillance_result = physical_module.assess_surveillance("Building A - Data Center")
    print(f"    Items Checked: {len(surveillance_result['findings'])}")
    print()
    
    # Environmental controls
    print("[*] Environmental Controls Assessment")
    env_result = physical_module.assess_environmental_controls("Building A - Data Center")
    print(f"    Items Checked: {len(env_result['findings'])}")
    print()


def example_6_report_generation():
    """Example 6: Generate assessment report"""
    print("=" * 60)
    print("Example 6: Report Generation")
    print("=" * 60)
    
    # Create engagement with findings
    scope = Scope(target_hosts=["192.168.1.1"])
    engagement = Engagement(
        engagement_id="PENTEST-2024-003",
        client_name="Demo Corporation",
        start_date="2024-01-15",
        end_date="2024-01-20",
        scope=scope
    )
    
    # Add sample findings
    findings = [
        Finding(
            id="VULN-001",
            title="SQL Injection",
            description="SQL injection in user login",
            severity=SeverityLevel.CRITICAL,
            affected_component="Login Module",
            recommendation="Use parameterized queries"
        ),
        Finding(
            id="VULN-002",
            title="Weak Encryption",
            description="Password stored with weak MD5 hash",
            severity=SeverityLevel.HIGH,
            affected_component="User Database",
            recommendation="Use bcrypt or PBKDF2"
        ),
    ]
    
    for finding in findings:
        engagement.add_finding(finding)
    
    # Generate reports
    report_generator = ReportGenerator(engagement)
    complete_report = report_generator.generate_complete_report()
    
    print(f"Report Generated for: {engagement.client_name}")
    print(f"Total Findings: {complete_report['executive_summary']['total_findings']}")
    print(f"Critical Findings: {complete_report['executive_summary']['critical_findings']}")
    print(f"Risk Rating: {complete_report['executive_summary']['risk_rating']}")
    print()
    
    # Export to formats
    print("[*] Exporting Report Formats")
    output_path = "reports/example_report"
    
    try:
        HTMLReporter.generate(complete_report, f"{output_path}.html")
        print(f"    ✓ HTML report saved to {output_path}.html")
    except Exception as e:
        print(f"    ✗ Error saving HTML report: {e}")
    
    try:
        JSONReporter.generate(complete_report, f"{output_path}.json")
        print(f"    ✓ JSON report saved to {output_path}.json")
    except Exception as e:
        print(f"    ✗ Error saving JSON report: {e}")
    
    print()


def example_7_framework_phases():
    """Example 7: Work through OSSTMM phases"""
    print("=" * 60)
    print("Example 7: OSSTMM Framework Phases")
    print("=" * 60)
    
    scope = Scope(target_hosts=["192.168.1.1"])
    engagement = Engagement(
        engagement_id="PENTEST-2024-004",
        client_name="Phase Test Corp",
        start_date="2024-01-15",
        end_date="2024-01-20",
        scope=scope
    )
    
    framework = OSSTPTest(engagement)
    
    # Add tests for different phases
    tests = [
        SecurityTest("T001", "Network Scanning", Phase.DISCOVERY, TestType.NETWORK, "192.168.1.0/24"),
        SecurityTest("T002", "Port Enumeration", Phase.ENUMERATION, TestType.NETWORK, "192.168.1.1"),
        SecurityTest("T003", "Vulnerability Scan", Phase.VULNERABILITY_ANALYSIS, TestType.NETWORK, "192.168.1.1"),
        SecurityTest("T004", "Exploitation Attempt", Phase.EXPLOITATION, TestType.APPLICATION, "192.168.1.1"),
    ]
    
    for test in tests:
        framework.add_test(test)
    
    # Execute phases
    for phase in [Phase.DISCOVERY, Phase.ENUMERATION, Phase.VULNERABILITY_ANALYSIS]:
        framework.move_to_phase(phase)
        framework.execute_phase(phase)
        print(f"[+] Phase {phase.value} completed")
    
    # Show statistics
    stats = framework.get_statistics()
    print(f"\nTest Execution Statistics:")
    print(f"  Total Tests: {stats['total_tests']}")
    print(f"  Completed: {stats['completed_tests']}")
    print(f"  Pending: {stats['pending_tests']}")
    print()


def main():
    """Run all examples"""
    print("\n")
    print("*" * 60)
    print("OSSTMM Penetration Testing Framework - Examples")
    print("*" * 60)
    print("\n")
    
    try:
        example_1_basic_engagement()
        example_2_add_findings()
        example_3_network_testing()
        example_4_application_testing()
        example_5_physical_security()
        example_6_report_generation()
        example_7_framework_phases()
        
        print("=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error running examples: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
