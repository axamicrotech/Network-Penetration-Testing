#!/usr/bin/env python3
"""
OSSTMM Framework Quick Start Demo
Demonstrates basic framework usage
"""

import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from src.osstmm.framework import (
    OSSTPTest, Scope, Engagement, Finding, SeverityLevel, TestType
)
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_formats import HTMLReporter
from datetime import datetime


def quick_start_demo():
    """Quick start demonstration"""
    
    print("\n" + "="*70)
    print("OSSTMM PENETRATION TESTING FRAMEWORK - QUICK START DEMO")
    print("="*70 + "\n")
    
    # Step 1: Define the scope
    print("[STEP 1] Defining Test Scope...")
    scope = Scope(
        target_hosts=["192.168.1.100", "192.168.1.101"],
        target_networks=["192.168.1.0/24"],
        target_applications=["WebApp v1.0"],
        test_types=[TestType.NETWORK, TestType.APPLICATION]
    )
    print("[+] Scope defined successfully")
    print(f"  - Target Hosts: {scope.target_hosts}")
    print(f"  - Target Networks: {scope.target_networks}")
    print(f"  - Test Types: {[t.value for t in scope.test_types]}\n")
    
    # Step 2: Create an engagement
    print("[STEP 2] Creating Engagement...")
    engagement = Engagement(
        engagement_id="DEMO-2024-001",
        client_name="Demo Company Inc.",
        start_date=datetime.now().isoformat(),
        end_date="2024-12-31",
        scope=scope,
        test_team=["Security Analyst 1", "Security Analyst 2"],
        objective="Comprehensive penetration test to identify security vulnerabilities"
    )
    print("[+] Engagement created successfully")
    print(f"  - ID: {engagement.engagement_id}")
    print(f"  - Client: {engagement.client_name}")
    print(f"  - Status: {engagement.status}")
    print(f"  - Team Size: {len(engagement.test_team)}\n")
    
    # Step 3: Initialize framework
    print("[STEP 3] Initializing OSSTMM Framework...")
    framework = OSSTPTest(engagement)
    print("[+] Framework initialized")
    print(f"  - Current Phase: {framework.current_phase.value}\n")
    
    # Step 4: Add sample findings
    print("[STEP 4] Adding Security Findings...")
    
    findings_data = [
        {
            "id": "VULN-001",
            "title": "SQL Injection in Login Form",
            "description": "The login form is vulnerable to SQL injection attacks through the username parameter",
            "severity": SeverityLevel.CRITICAL,
            "component": "Authentication Module",
            "recommendation": "Use parameterized queries and implement input validation",
            "cve": ["CVE-2023-12345"]
        },
        {
            "id": "VULN-002",
            "title": "Weak Password Policy",
            "description": "System allows passwords as short as 4 characters without complexity requirements",
            "severity": SeverityLevel.HIGH,
            "component": "User Management",
            "recommendation": "Enforce minimum 12 character passwords with complexity (upper, lower, numbers, special chars)",
            "cve": []
        },
        {
            "id": "VULN-003",
            "title": "Missing Security Headers",
            "description": "Web application is missing critical security headers",
            "severity": SeverityLevel.MEDIUM,
            "component": "Web Server Configuration",
            "recommendation": "Implement Content-Security-Policy, X-Frame-Options, Strict-Transport-Security headers",
            "cve": []
        },
        {
            "id": "VULN-004",
            "title": "Insecure Direct Object Reference (IDOR)",
            "description": "User can access other users' profiles by modifying user ID parameter",
            "severity": SeverityLevel.HIGH,
            "component": "User Profile Module",
            "recommendation": "Implement proper authorization checks for each request",
            "cve": ["CVE-2023-54321"]
        },
        {
            "id": "INFO-001",
            "title": "Server Information Disclosure",
            "description": "Server version is disclosed in HTTP headers",
            "severity": SeverityLevel.INFO,
            "component": "Web Server",
            "recommendation": "Remove or obfuscate server version information",
            "cve": []
        }
    ]
    
    for finding_data in findings_data:
        finding = Finding(
            id=finding_data["id"],
            title=finding_data["title"],
            description=finding_data["description"],
            severity=finding_data["severity"],
            affected_component=finding_data["component"],
            recommendation=finding_data["recommendation"],
            cve_references=finding_data["cve"]
        )
        engagement.add_finding(finding)
    
    print(f"[+] {len(findings_data)} findings added successfully")
    print(f"  - Critical: {len(engagement.get_critical_findings())}")
    print(f"  - High: {len(engagement.get_findings_by_severity(SeverityLevel.HIGH))}")
    print(f"  - Medium: {len(engagement.get_findings_by_severity(SeverityLevel.MEDIUM))}")
    print(f"  - Info: {len(engagement.get_findings_by_severity(SeverityLevel.INFO))}\n")
    
    # Step 5: Get framework statistics
    print("[STEP 5] Framework Statistics")
    stats = framework.get_statistics()
    print("[+] Statistics generated")
    print(f"  - Total Tests: {stats['total_tests']}")
    print(f"  - Total Findings: {stats['total_findings']}")
    print(f"  - Critical Findings: {stats['critical_findings']}\n")
    
    # Step 6: Generate report
    print("[STEP 6] Generating Assessment Report...")
    report_gen = ReportGenerator(engagement)
    report_data = report_gen.generate_complete_report()
    print("[+] Report generated successfully")
    print(f"  - Risk Rating: {report_data['executive_summary']['risk_rating']}")
    print(f"  - Total Findings: {report_data['executive_summary']['total_findings']}\n")
    
    # Step 7: Export report
    print("[STEP 7] Exporting Report Formats...")
    
    try:
        # Ensure reports directory exists
        Path("reports").mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        html_path = f"reports/demo_report_{timestamp}.html"
        
        HTMLReporter.generate(report_data, html_path)
        print(f"[+] HTML report saved to: {html_path}")
        
    except Exception as e:
        print(f"[-] Error generating report: {e}")
    
    # Step 8: Summary
    print("\n" + "="*70)
    print("QUICK START DEMO COMPLETED")
    print("="*70)
    print("\nKey Components Demonstrated:")
    print("  [+] Scope definition and management")
    print("  [+] Engagement creation and tracking")
    print("  [+] Security finding management")
    print("  [+] OSSTMM framework initialization")
    print("  [+] Report generation and export")
    
    print("\nNext Steps:")
    print("  1. Review the generated HTML report in the 'reports' directory")
    print("  2. Explore the examples.py file for more advanced usage")
    print("  3. Use main.py CLI for command-line operations")
    print("  4. Review README.md for detailed documentation")
    
    print("\nUseful Commands:")
    print("  python main.py create-engagement --help")
    print("  python main.py network-scan --help")
    print("  python main.py app-scan --help")
    print("  python main.py generate-report --help")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    try:
        quick_start_demo()
    except Exception as e:
        print(f"\n[-] Error running demo: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
