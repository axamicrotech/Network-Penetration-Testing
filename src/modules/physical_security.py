"""
Physical Security Testing Module
Implements physical security assessment capabilities
"""

from dataclasses import dataclass, field
from typing import List, Dict
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


@dataclass
class PhysicalSecurityFinding:
    """Represents a physical security finding"""
    finding_id: str
    location: str
    category: str  # Access Control, Surveillance, Environmental, etc.
    severity: str
    description: str
    recommendation: str
    discovered_date: str = field(default_factory=lambda: datetime.now().isoformat())


class PhysicalSecurityModule:
    """Physical security testing module"""
    
    def __init__(self):
        self.findings: List[PhysicalSecurityFinding] = []
        self.locations_assessed = []
        
    def assess_access_control(self, location: str) -> Dict:
        """
        Assess physical access control measures
        
        Args:
            location: Physical location to assess
            
        Returns:
            Dictionary with access control assessment
        """
        assessment = {
            "location": location,
            "findings": [],
            "recommendations": []
        }
        
        # Check points
        checks = {
            "Badge_Access_System": "Are access points using badge/card readers?",
            "Biometric_System": "Are biometric systems in use?",
            "Guard_Presence": "Are security guards present?",
            "Visitor_Log": "Is there a visitor sign-in log?",
            "Tailgating_Risk": "Can unauthorized persons tailgate?",
            "Perimeter_Fencing": "Is perimeter secured with fencing?",
            "Lighting": "Is adequate lighting present during night hours?"
        }
        
        for check, description in checks.items():
            assessment["findings"].append({
                "check": check,
                "question": description,
                "status": "requires_verification"
            })
        
        logger.info(f"Access control assessment completed for {location}")
        return assessment
    
    def assess_surveillance(self, location: str) -> Dict:
        """
        Assess surveillance systems
        
        Args:
            location: Physical location to assess
            
        Returns:
            Dictionary with surveillance assessment
        """
        assessment = {
            "location": location,
            "findings": [],
            "camera_coverage": {},
            "recommendations": []
        }
        
        surveillance_checks = {
            "CCTV_Coverage": "Are all critical areas covered by CCTV?",
            "Recording_Quality": "Is recording quality adequate?",
            "Recording_Retention": "Is adequate recording retention in place?",
            "Monitoring_24x7": "Is surveillance monitored 24/7?",
            "Camera_Placement": "Are cameras positioned to prevent tampering?",
            "Blind_Spots": "Are there any blind spots in camera coverage?",
            "Access_Log": "Is surveillance access logged?"
        }
        
        for check, description in surveillance_checks.items():
            assessment["findings"].append({
                "check": check,
                "question": description,
                "status": "requires_verification"
            })
        
        logger.info(f"Surveillance assessment completed for {location}")
        return assessment
    
    def assess_environmental_controls(self, location: str) -> Dict:
        """
        Assess environmental security controls
        
        Args:
            location: Physical location to assess
            
        Returns:
            Dictionary with environmental controls assessment
        """
        assessment = {
            "location": location,
            "findings": [],
            "recommendations": []
        }
        
        environmental_checks = {
            "Fire_Detection": "Are fire detection systems present?",
            "Fire_Suppression": "Are fire suppression systems installed?",
            "Emergency_Exit": "Are clearly marked emergency exits available?",
            "Temperature_Control": "Is HVAC system adequate?",
            "Humidity_Control": "Is humidity level controlled?",
            "Power_Backup": "Is backup power (UPS/Generator) available?",
            "Water_Leak_Detection": "Is water leak detection present?"
        }
        
        for check, description in environmental_checks.items():
            assessment["findings"].append({
                "check": check,
                "question": description,
                "status": "requires_verification"
            })
        
        logger.info(f"Environmental controls assessment completed for {location}")
        return assessment
    
    def assess_data_center_security(self, location: str) -> Dict:
        """
        Assess data center specific security
        
        Args:
            location: Data center location to assess
            
        Returns:
            Dictionary with data center security assessment
        """
        assessment = {
            "location": location,
            "server_room_access": {},
            "cable_management": {},
            "findings": [],
            "recommendations": []
        }
        
        datacenter_checks = {
            "Locked_Server_Racks": "Are server racks locked?",
            "Cable_Labeling": "Are cables properly labeled?",
            "Cable_Management": "Is cable management organized?",
            "Hot_Aisle_Cold_Aisle": "Is hot/cold aisle containment implemented?",
            "Environmental_Monitoring": "Are environmental sensors present?",
            "Access_Logging": "Is access to server room logged?",
            "Redundant_Systems": "Are critical systems redundant?"
        }
        
        for check, description in datacenter_checks.items():
            assessment["findings"].append({
                "check": check,
                "question": description,
                "status": "requires_verification"
            })
        
        logger.info(f"Data center security assessment completed for {location}")
        return assessment
    
    def social_engineering_assessment(self, target_location: str) -> Dict:
        """
        Assess social engineering vulnerabilities
        
        Args:
            target_location: Location to assess
            
        Returns:
            Dictionary with social engineering assessment
        """
        assessment = {
            "location": target_location,
            "findings": [],
            "recommendations": []
        }
        
        se_checks = {
            "Unauthorized_Access_Attempts": "Monitor for unauthorized access attempts",
            "Tailgating": "Test for tailgating vulnerabilities",
            "Pretexting": "Assess pretexting attack susceptibility",
            "Dumpster_Diving": "Check for sensitive information in waste",
            "Shoulder_Surfing": "Assess shoulder surfing vulnerabilities",
            "Badge_Visibility": "Are badges visible for harvesting?"
        }
        
        for check, description in se_checks.items():
            assessment["findings"].append({
                "check": check,
                "description": description,
                "status": "requires_verification"
            })
        
        logger.info(f"Social engineering assessment completed for {target_location}")
        return assessment
    
    def add_finding(self, finding: PhysicalSecurityFinding) -> None:
        """Add a physical security finding"""
        self.findings.append(finding)
        logger.info(f"Physical security finding added: {finding.description}")
    
    def generate_assessment_report(self) -> Dict:
        """Generate a comprehensive physical security assessment report"""
        report = {
            "total_findings": len(self.findings),
            "critical_findings": len([f for f in self.findings if f.severity == "CRITICAL"]),
            "high_findings": len([f for f in self.findings if f.severity == "HIGH"]),
            "medium_findings": len([f for f in self.findings if f.severity == "MEDIUM"]),
            "low_findings": len([f for f in self.findings if f.severity == "LOW"]),
            "findings_by_category": {},
            "all_findings": []
        }
        
        for finding in self.findings:
            if finding.category not in report["findings_by_category"]:
                report["findings_by_category"][finding.category] = []
            
            report["findings_by_category"][finding.category].append({
                "id": finding.finding_id,
                "severity": finding.severity,
                "description": finding.description
            })
            
            report["all_findings"].append({
                "id": finding.finding_id,
                "location": finding.location,
                "category": finding.category,
                "severity": finding.severity,
                "description": finding.description,
                "recommendation": finding.recommendation
            })
        
        return report
