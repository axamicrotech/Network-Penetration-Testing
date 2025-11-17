"""
OSSTMM Framework Core Module
Defines the main framework for penetration testing based on OSSTMM methodology.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Dict, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class Phase(Enum):
    """OSSTMM Testing Phases"""
    PLANNING = "planning"
    DISCOVERY = "discovery"
    ENUMERATION = "enumeration"
    VULNERABILITY_ANALYSIS = "vulnerability_analysis"
    EXPLOITATION = "exploitation"
    REPORTING = "reporting"


class SeverityLevel(Enum):
    """Vulnerability Severity Levels"""
    CRITICAL = 5
    HIGH = 4
    MEDIUM = 3
    LOW = 2
    INFO = 1


class TestType(Enum):
    """Types of Security Tests"""
    NETWORK = "network"
    APPLICATION = "application"
    PHYSICAL = "physical"
    WIRELESS = "wireless"
    SOCIAL_ENGINEERING = "social_engineering"


@dataclass
class Scope:
    """Defines the scope of the penetration test"""
    target_hosts: List[str] = field(default_factory=list)
    target_networks: List[str] = field(default_factory=list)
    target_applications: List[str] = field(default_factory=list)
    excluded_hosts: List[str] = field(default_factory=list)
    test_types: List[TestType] = field(default_factory=list)
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    
    def is_in_scope(self, target: str) -> bool:
        """Check if a target is within the test scope"""
        return target in self.target_hosts or target in self.target_networks


@dataclass
class Finding:
    """Represents a security finding"""
    id: str
    title: str
    description: str
    severity: SeverityLevel
    affected_component: str
    recommendation: str
    evidence: List[str] = field(default_factory=list)
    cve_references: List[str] = field(default_factory=list)
    discovered_date: str = field(default_factory=lambda: datetime.now().isoformat())


@dataclass
class Engagement:
    """Represents a penetration testing engagement"""
    engagement_id: str
    client_name: str
    start_date: str
    end_date: str
    scope: Scope
    test_team: List[str] = field(default_factory=list)
    methodology: str = "OSSTMM"
    objective: str = ""
    findings: List[Finding] = field(default_factory=list)
    status: str = "active"
    
    def add_finding(self, finding: Finding) -> None:
        """Add a finding to the engagement"""
        self.findings.append(finding)
        logger.info(f"Finding added: {finding.title}")
    
    def get_critical_findings(self) -> List[Finding]:
        """Get all critical severity findings"""
        return [f for f in self.findings if f.severity == SeverityLevel.CRITICAL]
    
    def get_findings_by_severity(self, severity: SeverityLevel) -> List[Finding]:
        """Get findings filtered by severity level"""
        return [f for f in self.findings if f.severity == severity]


@dataclass
class SecurityTest:
    """Base class for security tests"""
    test_id: str
    test_name: str
    phase: Phase
    test_type: TestType
    target: str
    status: str = "pending"
    results: Dict = field(default_factory=dict)
    executed_timestamp: Optional[str] = None
    
    def execute(self) -> bool:
        """Execute the security test"""
        self.status = "executing"
        self.executed_timestamp = datetime.now().isoformat()
        logger.info(f"Executing test: {self.test_name}")
        return True
    
    def mark_complete(self) -> None:
        """Mark test as complete"""
        self.status = "completed"


class OSSTPTest:
    """Main OSSTMM Testing Framework"""
    
    def __init__(self, engagement: Engagement):
        self.engagement = engagement
        self.tests: List[SecurityTest] = []
        self.current_phase = Phase.PLANNING
        self.logger = logging.getLogger(__name__)
        
    def add_test(self, test: SecurityTest) -> None:
        """Add a test to the test suite"""
        self.tests.append(test)
        self.logger.info(f"Test added: {test.test_name}")
    
    def move_to_phase(self, phase: Phase) -> None:
        """Move to the next phase of testing"""
        self.current_phase = phase
        self.logger.info(f"Moving to phase: {phase.value}")
    
    def get_tests_by_phase(self, phase: Phase) -> List[SecurityTest]:
        """Get all tests for a specific phase"""
        return [t for t in self.tests if t.phase == phase]
    
    def execute_phase(self, phase: Phase) -> None:
        """Execute all tests in a specific phase"""
        phase_tests = self.get_tests_by_phase(phase)
        self.logger.info(f"Executing {len(phase_tests)} tests in phase: {phase.value}")
        
        for test in phase_tests:
            test.execute()
            test.mark_complete()
    
    def get_statistics(self) -> Dict:
        """Get test execution statistics"""
        total_tests = len(self.tests)
        completed_tests = sum(1 for t in self.tests if t.status == "completed")
        
        return {
            "total_tests": total_tests,
            "completed_tests": completed_tests,
            "pending_tests": total_tests - completed_tests,
            "total_findings": len(self.engagement.findings),
            "critical_findings": len(self.engagement.get_critical_findings())
        }
