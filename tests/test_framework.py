"""
Comprehensive Unit Tests for OSSTMM Framework
Tests cover core framework, security modules, and reporting functionality
"""

import unittest
from datetime import datetime
from src.osstmm.framework import (
    OSSTPTest, Scope, Engagement, SecurityTest, Finding,
    Phase, TestType, SeverityLevel
)
from src.modules.network_security import NetworkSecurityModule
from src.modules.application_security import ApplicationSecurityModule
from src.modules.physical_security import PhysicalSecurityModule
from src.reporting.report_generator import ReportGenerator


class TestOSSTPFramework(unittest.TestCase):
    """Test OSSTMM framework core functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scope = Scope(
            target_hosts=["192.168.1.1"],
            target_networks=["192.168.1.0/24"],
            test_types=[TestType.NETWORK]
        )
        
        self.engagement = Engagement(
            engagement_id="TEST-001",
            client_name="Test Client",
            start_date=datetime.now().isoformat(),
            end_date="2024-12-31",
            scope=self.scope
        )
    
    def test_engagement_creation(self):
        """Test engagement creation"""
        self.assertEqual(self.engagement.engagement_id, "TEST-001")
        self.assertEqual(self.engagement.client_name, "Test Client")
        self.assertEqual(self.engagement.status, "active")
    
    def test_scope_validation(self):
        """Test scope validation"""
        self.assertIn("192.168.1.1", self.scope.target_hosts)
        self.assertIn(TestType.NETWORK, self.scope.test_types)
    
    def test_finding_creation(self):
        """Test finding creation"""
        finding = Finding(
            id="VULN-001",
            title="Test Vulnerability",
            description="Test description",
            severity=SeverityLevel.HIGH,
            affected_component="Test Component",
            recommendation="Test recommendation"
        )
        
        self.assertEqual(finding.id, "VULN-001")
        self.assertEqual(finding.severity, SeverityLevel.HIGH)
    
    def test_add_finding_to_engagement(self):
        """Test adding finding to engagement"""
        finding = Finding(
            id="VULN-001",
            title="Test Vulnerability",
            description="Test description",
            severity=SeverityLevel.CRITICAL,
            affected_component="Test Component",
            recommendation="Test recommendation"
        )
        
        self.engagement.add_finding(finding)
        self.assertEqual(len(self.engagement.findings), 1)
        self.assertIn(finding, self.engagement.findings)
    
    def test_get_critical_findings(self):
        """Test filtering critical findings"""
        critical = Finding(
            id="VULN-001",
            title="Critical",
            description="Test",
            severity=SeverityLevel.CRITICAL,
            affected_component="Test",
            recommendation="Test"
        )
        
        high = Finding(
            id="VULN-002",
            title="High",
            description="Test",
            severity=SeverityLevel.HIGH,
            affected_component="Test",
            recommendation="Test"
        )
        
        self.engagement.add_finding(critical)
        self.engagement.add_finding(high)
        
        critical_findings = self.engagement.get_critical_findings()
        self.assertEqual(len(critical_findings), 1)
        self.assertEqual(critical_findings[0].id, "VULN-001")
    
    def test_framework_initialization(self):
        """Test OSSTMM framework initialization"""
        framework = OSSTPTest(self.engagement)
        self.assertEqual(framework.current_phase, Phase.PLANNING)
        self.assertEqual(len(framework.tests), 0)
    
    def test_add_test_to_framework(self):
        """Test adding tests to framework"""
        framework = OSSTPTest(self.engagement)
        test = SecurityTest(
            test_id="T001",
            test_name="Port Scan",
            phase=Phase.DISCOVERY,
            test_type=TestType.NETWORK,
            target="192.168.1.1"
        )
        
        framework.add_test(test)
        self.assertEqual(len(framework.tests), 1)
    
    def test_phase_transition(self):
        """Test phase transitions"""
        framework = OSSTPTest(self.engagement)
        self.assertEqual(framework.current_phase, Phase.PLANNING)
        
        framework.move_to_phase(Phase.DISCOVERY)
        self.assertEqual(framework.current_phase, Phase.DISCOVERY)
    
    def test_get_statistics(self):
        """Test statistics generation"""
        framework = OSSTPTest(self.engagement)
        
        # Add tests
        for i in range(3):
            test = SecurityTest(
                test_id=f"T{i:03d}",
                test_name=f"Test {i}",
                phase=Phase.DISCOVERY,
                test_type=TestType.NETWORK,
                target="192.168.1.1"
            )
            framework.add_test(test)
        
        # Execute some tests
        framework.tests[0].execute()
        framework.tests[0].mark_complete()
        
        stats = framework.get_statistics()
        self.assertEqual(stats['total_tests'], 3)
        self.assertEqual(stats['completed_tests'], 1)


class TestNetworkModule(unittest.TestCase):
    """Test network security module"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.network_module = NetworkSecurityModule()
    
    def test_module_initialization(self):
        """Test network module initialization"""
        self.assertEqual(len(self.network_module.discovered_hosts), 0)
        self.assertEqual(len(self.network_module.scan_results), 0)


class TestApplicationModule(unittest.TestCase):
    """Test application security module"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.app_module = ApplicationSecurityModule()
    
    def test_module_initialization(self):
        """Test application module initialization"""
        self.assertEqual(len(self.app_module.findings), 0)


class TestPhysicalModule(unittest.TestCase):
    """Test physical security module"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.physical_module = PhysicalSecurityModule()
    
    def test_access_control_assessment(self):
        """Test access control assessment"""
        result = self.physical_module.assess_access_control("Test Location")
        self.assertEqual(result['location'], "Test Location")
        self.assertGreater(len(result['findings']), 0)
    
    def test_surveillance_assessment(self):
        """Test surveillance assessment"""
        result = self.physical_module.assess_surveillance("Test Location")
        self.assertEqual(result['location'], "Test Location")
        self.assertGreater(len(result['findings']), 0)
    
    def test_environmental_assessment(self):
        """Test environmental controls assessment"""
        result = self.physical_module.assess_environmental_controls("Test Location")
        self.assertEqual(result['location'], "Test Location")
        self.assertGreater(len(result['findings']), 0)
    
    def test_datacenter_assessment(self):
        """Test data center security assessment"""
        result = self.physical_module.assess_data_center_security("Data Center")
        self.assertIn('location', result)
        self.assertIn('findings', result)
        self.assertEqual(result['location'], "Data Center")
    
    def test_social_engineering_assessment(self):
        """Test social engineering assessment"""
        result = self.physical_module.social_engineering_assessment("Building A")
        self.assertEqual(result['location'], "Building A")
        self.assertIn('findings', result)
        self.assertGreater(len(result['findings']), 0)


# ============================================================================
# EXPANDED SCOPE TESTS
# ============================================================================

class TestScopeManagement(unittest.TestCase):
    """Comprehensive tests for Scope management"""
    
    def test_scope_with_all_attributes(self):
        """Test scope with all attributes populated"""
        scope = Scope(
            target_hosts=["192.168.1.1", "192.168.1.2"],
            target_networks=["192.168.1.0/24", "10.0.0.0/8"],
            target_applications=["WebApp", "API"],
            excluded_hosts=["192.168.1.254"],
            test_types=[TestType.NETWORK, TestType.APPLICATION],
            start_date="2024-01-15",
            end_date="2024-01-20"
        )
        
        self.assertEqual(len(scope.target_hosts), 2)
        self.assertEqual(len(scope.target_networks), 2)
        self.assertEqual(len(scope.target_applications), 2)
        self.assertEqual(len(scope.excluded_hosts), 1)
        self.assertEqual(len(scope.test_types), 2)
    
    def test_scope_is_in_scope(self):
        """Test scope validation for targets"""
        scope = Scope(
            target_hosts=["192.168.1.1"],
            target_networks=["192.168.2.0/24"]
        )
        
        self.assertTrue(scope.is_in_scope("192.168.1.1"))
        self.assertFalse(scope.is_in_scope("192.168.1.2"))
    
    def test_empty_scope(self):
        """Test scope with empty attributes"""
        scope = Scope()
        
        self.assertEqual(len(scope.target_hosts), 0)
        self.assertEqual(len(scope.target_networks), 0)
        self.assertEqual(len(scope.test_types), 0)


# ============================================================================
# EXPANDED ENGAGEMENT TESTS
# ============================================================================

class TestEngagementManagement(unittest.TestCase):
    """Comprehensive tests for Engagement management"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scope = Scope(target_hosts=["192.168.1.1"])
        self.engagement = Engagement(
            engagement_id="TEST-001",
            client_name="Test Client",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=self.scope
        )
    
    def test_engagement_with_team(self):
        """Test engagement with team members"""
        engagement = Engagement(
            engagement_id="TEST-002",
            client_name="Client",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=self.scope,
            test_team=["Alice", "Bob", "Charlie"]
        )
        
        self.assertEqual(len(engagement.test_team), 3)
        self.assertIn("Alice", engagement.test_team)
    
    def test_engagement_with_objective(self):
        """Test engagement with objective"""
        objective = "Comprehensive security assessment"
        engagement = Engagement(
            engagement_id="TEST-003",
            client_name="Client",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=self.scope,
            objective=objective
        )
        
        self.assertEqual(engagement.objective, objective)
    
    def test_get_findings_by_severity(self):
        """Test filtering findings by severity"""
        findings = []
        for i, severity in enumerate([SeverityLevel.CRITICAL, SeverityLevel.HIGH, 
                                      SeverityLevel.MEDIUM, SeverityLevel.LOW]):
            finding = Finding(
                id=f"VULN-{i:03d}",
                title=f"Vulnerability {i}",
                description="Test",
                severity=severity,
                affected_component="Component",
                recommendation="Fix it"
            )
            findings.append(finding)
            self.engagement.add_finding(finding)
        
        critical = self.engagement.get_findings_by_severity(SeverityLevel.CRITICAL)
        high = self.engagement.get_findings_by_severity(SeverityLevel.HIGH)
        medium = self.engagement.get_findings_by_severity(SeverityLevel.MEDIUM)
        low = self.engagement.get_findings_by_severity(SeverityLevel.LOW)
        
        self.assertEqual(len(critical), 1)
        self.assertEqual(len(high), 1)
        self.assertEqual(len(medium), 1)
        self.assertEqual(len(low), 1)
    
    def test_multiple_findings_addition(self):
        """Test adding multiple findings"""
        for i in range(10):
            finding = Finding(
                id=f"V{i}",
                title=f"Finding {i}",
                description="Test",
                severity=SeverityLevel.MEDIUM,
                affected_component="Component",
                recommendation="Fix"
            )
            self.engagement.add_finding(finding)
        
        self.assertEqual(len(self.engagement.findings), 10)


# ============================================================================
# EXPANDED FINDING TESTS
# ============================================================================

class TestFindingManagement(unittest.TestCase):
    """Comprehensive tests for Finding management"""
    
    def test_finding_with_cve_references(self):
        """Test finding with CVE references"""
        finding = Finding(
            id="VULN-001",
            title="SQL Injection",
            description="SQL injection vulnerability",
            severity=SeverityLevel.CRITICAL,
            affected_component="Database Layer",
            recommendation="Use parameterized queries",
            cve_references=["CVE-2023-12345", "CVE-2023-54321"]
        )
        
        self.assertEqual(len(finding.cve_references), 2)
        self.assertIn("CVE-2023-12345", finding.cve_references)
    
    def test_finding_with_evidence(self):
        """Test finding with evidence"""
        evidence_list = ["screenshot_1.png", "log_extract.txt", "proof_of_concept.py"]
        finding = Finding(
            id="VULN-002",
            title="XSS Vulnerability",
            description="Cross-site scripting",
            severity=SeverityLevel.HIGH,
            affected_component="Web Form",
            recommendation="Implement input validation",
            evidence=evidence_list
        )
        
        self.assertEqual(len(finding.evidence), 3)
        self.assertIn("screenshot_1.png", finding.evidence)
    
    def test_finding_severity_levels(self):
        """Test all finding severity levels"""
        severity_levels = [
            SeverityLevel.CRITICAL,
            SeverityLevel.HIGH,
            SeverityLevel.MEDIUM,
            SeverityLevel.LOW,
            SeverityLevel.INFO
        ]
        
        findings = []
        for i, severity in enumerate(severity_levels):
            finding = Finding(
                id=f"V{i}",
                title=f"Finding {severity.name}",
                description="Test",
                severity=severity,
                affected_component="Test",
                recommendation="Test"
            )
            findings.append(finding)
        
        self.assertEqual(len(findings), 5)
        self.assertEqual(findings[0].severity, SeverityLevel.CRITICAL)
        self.assertEqual(findings[4].severity, SeverityLevel.INFO)


# ============================================================================
# EXPANDED SECURITY TEST TESTS
# ============================================================================

class TestSecurityTestManagement(unittest.TestCase):
    """Comprehensive tests for SecurityTest management"""
    
    def test_security_test_creation(self):
        """Test security test creation"""
        test = SecurityTest(
            test_id="T001",
            test_name="Port Scan",
            phase=Phase.DISCOVERY,
            test_type=TestType.NETWORK,
            target="192.168.1.1"
        )
        
        self.assertEqual(test.test_id, "T001")
        self.assertEqual(test.status, "pending")
        self.assertEqual(test.phase, Phase.DISCOVERY)
    
    def test_security_test_execution(self):
        """Test security test execution"""
        test = SecurityTest(
            test_id="T001",
            test_name="Port Scan",
            phase=Phase.DISCOVERY,
            test_type=TestType.NETWORK,
            target="192.168.1.1"
        )
        
        self.assertEqual(test.status, "pending")
        test.execute()
        self.assertEqual(test.status, "executing")
        test.mark_complete()
        self.assertEqual(test.status, "completed")
        self.assertIsNotNone(test.executed_timestamp)
    
    def test_security_test_with_results(self):
        """Test security test with results"""
        test = SecurityTest(
            test_id="T002",
            test_name="Service Enumeration",
            phase=Phase.ENUMERATION,
            test_type=TestType.NETWORK,
            target="192.168.1.1",
            results={"port_80": "HTTP", "port_443": "HTTPS"}
        )
        
        self.assertIn("port_80", test.results)
        self.assertEqual(test.results["port_80"], "HTTP")


# ============================================================================
# EXPANDED FRAMEWORK TESTS
# ============================================================================

class TestFrameworkPhases(unittest.TestCase):
    """Comprehensive tests for Framework phases"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scope = Scope(target_hosts=["192.168.1.1"])
        self.engagement = Engagement(
            engagement_id="TEST-001",
            client_name="Test",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=self.scope
        )
        self.framework = OSSTPTest(self.engagement)
    
    def test_all_phases_exist(self):
        """Test all OSSTMM phases exist"""
        phases = [Phase.PLANNING, Phase.DISCOVERY, Phase.ENUMERATION,
                 Phase.VULNERABILITY_ANALYSIS, Phase.EXPLOITATION, Phase.REPORTING]
        
        for phase in phases:
            self.assertIsNotNone(phase.value)
    
    def test_phase_sequence(self):
        """Test phase transitions in sequence"""
        phases = [Phase.PLANNING, Phase.DISCOVERY, Phase.ENUMERATION,
                 Phase.VULNERABILITY_ANALYSIS, Phase.EXPLOITATION, Phase.REPORTING]
        
        current_phase = self.framework.current_phase
        self.assertEqual(current_phase, Phase.PLANNING)
        
        for phase in phases[1:]:
            self.framework.move_to_phase(phase)
            self.assertEqual(self.framework.current_phase, phase)
    
    def test_get_tests_by_phase(self):
        """Test retrieving tests by phase"""
        for i, phase in enumerate([Phase.DISCOVERY, Phase.ENUMERATION, Phase.DISCOVERY]):
            test = SecurityTest(
                test_id=f"T{i}",
                test_name=f"Test {i}",
                phase=phase,
                test_type=TestType.NETWORK,
                target="192.168.1.1"
            )
            self.framework.add_test(test)
        
        discovery_tests = self.framework.get_tests_by_phase(Phase.DISCOVERY)
        enumeration_tests = self.framework.get_tests_by_phase(Phase.ENUMERATION)
        
        self.assertEqual(len(discovery_tests), 2)
        self.assertEqual(len(enumeration_tests), 1)
    
    def test_execute_phase(self):
        """Test executing all tests in a phase"""
        for i in range(3):
            test = SecurityTest(
                test_id=f"T{i}",
                test_name=f"Test {i}",
                phase=Phase.DISCOVERY,
                test_type=TestType.NETWORK,
                target="192.168.1.1"
            )
            self.framework.add_test(test)
        
        self.framework.execute_phase(Phase.DISCOVERY)
        
        for test in self.framework.get_tests_by_phase(Phase.DISCOVERY):
            self.assertEqual(test.status, "completed")


# ============================================================================
# EXPANDED NETWORK MODULE TESTS
# ============================================================================

class TestNetworkModuleAdvanced(unittest.TestCase):
    """Advanced tests for Network Security Module"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.network_module = NetworkSecurityModule()
    
    def test_port_scan_structure(self):
        """Test port scan result structure"""
        result = self.network_module.port_scan("192.168.1.1", [80, 443])
        
        self.assertIn('target', result)
        self.assertIn('open_ports', result)
        self.assertIn('closed_ports', result)
        self.assertIn('filtered_ports', result)
    
    def test_common_ports_list(self):
        """Test scanning common ports"""
        common_ports = [21, 22, 23, 25, 80, 110, 143, 443]
        result = self.network_module.port_scan("192.168.1.1", common_ports)
        
        total_ports = len(result['open_ports']) + len(result['closed_ports']) + len(result['filtered_ports'])
        self.assertEqual(total_ports, len(common_ports))
    
    def test_ssl_check_result_structure(self):
        """Test SSL/TLS check result structure"""
        result = self.network_module.check_ssl_tls("example.com", 443)
        
        self.assertIn('target', result)
        self.assertIn('port', result)
        self.assertIn('ssl_enabled', result)
        self.assertIn('vulnerabilities', result)
    
    def test_common_vulnerability_check(self):
        """Test common vulnerability check"""
        result = self.network_module.common_vulnerability_check("192.168.1.1")
        
        self.assertIn('target', result)
        self.assertIn('vulnerabilities', result)
        self.assertIsInstance(result['vulnerabilities'], list)


# ============================================================================
# EXPANDED APPLICATION MODULE TESTS
# ============================================================================

class TestApplicationModuleAdvanced(unittest.TestCase):
    """Advanced tests for Application Security Module"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.app_module = ApplicationSecurityModule()
    
    def test_xss_test_result_structure(self):
        """Test XSS test result structure"""
        result = self.app_module.test_xss("http://example.com/search", "q")
        
        self.assertIn('url', result)
        self.assertIn('parameter', result)
        self.assertIn('vulnerable', result)
        self.assertIn('payloads_tested', result)
    
    def test_sql_injection_test_result(self):
        """Test SQL injection test result structure"""
        result = self.app_module.test_sql_injection("http://example.com/login", "username")
        
        self.assertIn('url', result)
        self.assertIn('parameter', result)
        self.assertIn('vulnerable', result)
        self.assertIn('payloads_tested', result)
        self.assertIsInstance(result['payloads_tested'], list)
    
    def test_session_management_result(self):
        """Test session management test result"""
        result = self.app_module.test_session_management("http://example.com")
        
        self.assertIn('url', result)
        self.assertIn('secure_cookies', result)
        self.assertIn('httponly_flag', result)
        self.assertIn('samesite_attribute', result)
        self.assertIn('findings', result)
    
    def test_security_headers_check(self):
        """Test security headers check"""
        result = self.app_module.check_headers("http://example.com")
        
        self.assertIn('url', result)
        self.assertIn('present_headers', result)
        self.assertIn('missing_headers', result)
        self.assertIn('findings', result)


# ============================================================================
# EXPANDED PHYSICAL MODULE TESTS
# ============================================================================

class TestPhysicalModuleAdvanced(unittest.TestCase):
    """Advanced tests for Physical Security Module"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.physical_module = PhysicalSecurityModule()
    
    def test_all_assessments_available(self):
        """Test that all assessment methods are available"""
        self.assertTrue(hasattr(self.physical_module, 'assess_access_control'))
        self.assertTrue(hasattr(self.physical_module, 'assess_surveillance'))
        self.assertTrue(hasattr(self.physical_module, 'assess_environmental_controls'))
        self.assertTrue(hasattr(self.physical_module, 'assess_data_center_security'))
        self.assertTrue(hasattr(self.physical_module, 'social_engineering_assessment'))
    
    def test_assessment_result_structure(self):
        """Test assessment result structure"""
        assessments = [
            self.physical_module.assess_access_control("Location A"),
            self.physical_module.assess_surveillance("Location A"),
            self.physical_module.assess_environmental_controls("Location A")
        ]
        
        for assessment in assessments:
            self.assertIn('location', assessment)
            self.assertIn('findings', assessment)
    
    def test_multiple_location_assessments(self):
        """Test assessments for multiple locations"""
        locations = ["Building A", "Building B", "Data Center"]
        results = []
        
        for location in locations:
            result = self.physical_module.assess_access_control(location)
            results.append(result)
        
        self.assertEqual(len(results), 3)
        for i, result in enumerate(results):
            self.assertEqual(result['location'], locations[i])


# ============================================================================
# REPORTING TESTS
# ============================================================================

class TestReportGeneration(unittest.TestCase):
    """Tests for Report Generation"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scope = Scope(target_hosts=["192.168.1.1"])
        self.engagement = Engagement(
            engagement_id="TEST-001",
            client_name="Test Client",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=self.scope
        )
        
        # Add sample findings
        for i in range(5):
            finding = Finding(
                id=f"VULN-{i}",
                title=f"Vulnerability {i}",
                description="Test vulnerability",
                severity=SeverityLevel.HIGH if i % 2 == 0 else SeverityLevel.MEDIUM,
                affected_component="Test Component",
                recommendation="Fix this"
            )
            self.engagement.add_finding(finding)
    
    def test_report_generator_initialization(self):
        """Test report generator initialization"""
        report_gen = ReportGenerator(self.engagement)
        self.assertIsNotNone(report_gen.engagement)
        self.assertEqual(report_gen.engagement.engagement_id, "TEST-001")
    
    def test_executive_summary_generation(self):
        """Test executive summary generation"""
        report_gen = ReportGenerator(self.engagement)
        summary = report_gen.generate_executive_summary()
        
        self.assertIn('engagement_id', summary)
        self.assertIn('client_name', summary)
        self.assertIn('total_findings', summary)
        self.assertIn('critical_findings', summary)
        self.assertIn('risk_rating', summary)
    
    def test_findings_report_generation(self):
        """Test findings report generation"""
        report_gen = ReportGenerator(self.engagement)
        findings_report = report_gen.generate_findings_report()
        
        self.assertIn('total_findings', findings_report)
        self.assertIn('by_severity', findings_report)
    
    def test_scope_report_generation(self):
        """Test scope report generation"""
        report_gen = ReportGenerator(self.engagement)
        scope_report = report_gen.generate_scope_report()
        
        self.assertIn('target_hosts', scope_report)
        self.assertIn('target_networks', scope_report)
    
    def test_methodology_report_generation(self):
        """Test methodology report generation"""
        report_gen = ReportGenerator(self.engagement)
        methodology = report_gen.generate_methodology_report()
        
        self.assertIn('framework', methodology)
        self.assertIn('phases', methodology)
        self.assertEqual(len(methodology['phases']), 6)
    
    def test_recommendations_report_generation(self):
        """Test recommendations report generation"""
        report_gen = ReportGenerator(self.engagement)
        recommendations = report_gen.generate_recommendations_report()
        
        self.assertIn('immediate_actions', recommendations)
        self.assertIn('short_term_actions', recommendations)
        self.assertIn('long_term_actions', recommendations)
    
    def test_complete_report_generation(self):
        """Test complete report generation"""
        report_gen = ReportGenerator(self.engagement)
        complete_report = report_gen.generate_complete_report()
        
        self.assertIn('report_date', complete_report)
        self.assertIn('engagement', complete_report)
        self.assertIn('executive_summary', complete_report)
        self.assertIn('scope', complete_report)
        self.assertIn('methodology', complete_report)
        self.assertIn('findings', complete_report)
        self.assertIn('recommendations', complete_report)


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestIntegration(unittest.TestCase):
    """Integration tests combining multiple components"""
    
    def test_full_engagement_workflow(self):
        """Test a complete engagement workflow"""
        # Create scope
        scope = Scope(
            target_hosts=["192.168.1.1"],
            target_networks=["192.168.1.0/24"],
            test_types=[TestType.NETWORK, TestType.APPLICATION]
        )
        
        # Create engagement
        engagement = Engagement(
            engagement_id="INT-001",
            client_name="Integration Test",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=scope,
            test_team=["Tester 1", "Tester 2"]
        )
        
        # Initialize framework
        framework = OSSTPTest(engagement)
        
        # Add tests
        for i in range(3):
            test = SecurityTest(
                test_id=f"T{i}",
                test_name=f"Test {i}",
                phase=Phase.DISCOVERY,
                test_type=TestType.NETWORK,
                target="192.168.1.1"
            )
            framework.add_test(test)
        
        # Add findings
        finding = Finding(
            id="VULN-001",
            title="Test Vulnerability",
            description="Found during testing",
            severity=SeverityLevel.HIGH,
            affected_component="Web Server",
            recommendation="Apply patch"
        )
        engagement.add_finding(finding)
        
        # Generate report
        report_gen = ReportGenerator(engagement)
        report = report_gen.generate_complete_report()
        
        # Verify workflow
        self.assertEqual(len(framework.tests), 3)
        self.assertEqual(len(engagement.findings), 1)
        self.assertIn('executive_summary', report)
    
    def test_multiple_severity_findings_workflow(self):
        """Test workflow with multiple severity findings"""
        scope = Scope(target_hosts=["192.168.1.1"])
        engagement = Engagement(
            engagement_id="INT-002",
            client_name="Multi-Severity Test",
            start_date="2024-01-15",
            end_date="2024-01-20",
            scope=scope
        )
        
        # Add findings of each severity
        severities = [
            SeverityLevel.CRITICAL,
            SeverityLevel.HIGH,
            SeverityLevel.MEDIUM,
            SeverityLevel.LOW,
            SeverityLevel.INFO
        ]
        
        for i, severity in enumerate(severities):
            finding = Finding(
                id=f"V{i}",
                title=f"Finding {severity.name}",
                description="Test",
                severity=severity,
                affected_component="Component",
                recommendation="Fix"
            )
            engagement.add_finding(finding)
        
        # Verify all findings added
        self.assertEqual(len(engagement.findings), 5)
        self.assertEqual(len(engagement.get_critical_findings()), 1)


if __name__ == '__main__':
    unittest.main()
