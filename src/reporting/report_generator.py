"""
Report Generator Module
"""

from typing import Dict, List, Optional
from datetime import datetime
from dataclasses import asdict
import logging

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Main report generation class"""
    
    def __init__(self, engagement):
        self.engagement = engagement
        self.report_data = {}
        
    def generate_executive_summary(self) -> Dict:
        """
        Generate executive summary
        
        Returns:
            Dictionary with executive summary
        """
        summary = {
            "engagement_id": self.engagement.engagement_id,
            "client_name": self.engagement.client_name,
            "test_period": f"{self.engagement.start_date} to {self.engagement.end_date}",
            "methodology": self.engagement.methodology,
            "total_findings": len(self.engagement.findings),
            "critical_findings": len(self.engagement.get_critical_findings()),
            "risk_rating": self._calculate_risk_rating(),
            "executive_summary": self._generate_summary_text()
        }
        
        logger.info("Executive summary generated")
        return summary
    
    def generate_findings_report(self) -> Dict:
        """
        Generate detailed findings report
        
        Returns:
            Dictionary with findings organized by severity
        """
        findings_report = {
            "total_findings": len(self.engagement.findings),
            "by_severity": {}
        }
        
        # Organize findings by severity
        severity_levels = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"]
        
        for severity in severity_levels:
            from src.osstmm.framework import SeverityLevel
            findings = self.engagement.get_findings_by_severity(SeverityLevel[severity])
            findings_report["by_severity"][severity] = {
                "count": len(findings),
                "findings": [self._format_finding(f) for f in findings]
            }
        
        logger.info("Findings report generated")
        return findings_report
    
    def generate_scope_report(self) -> Dict:
        """
        Generate scope report
        
        Returns:
            Dictionary with scope details
        """
        scope = self.engagement.scope
        
        scope_report = {
            "target_hosts": scope.target_hosts,
            "target_networks": scope.target_networks,
            "target_applications": scope.target_applications,
            "excluded_hosts": scope.excluded_hosts,
            "test_types": [t.value for t in scope.test_types],
            "test_period": f"{scope.start_date} to {scope.end_date}"
        }
        
        logger.info("Scope report generated")
        return scope_report
    
    def generate_methodology_report(self) -> Dict:
        """
        Generate methodology report
        
        Returns:
            Dictionary with methodology details
        """
        methodology_report = {
            "framework": self.engagement.methodology,
            "phases": [
                "Planning",
                "Discovery",
                "Enumeration",
                "Vulnerability Analysis",
                "Exploitation",
                "Reporting"
            ],
            "description": "OSSTMM (Open Source Security Testing Methodology Manual) provides a comprehensive framework for security testing."
        }
        
        logger.info("Methodology report generated")
        return methodology_report
    
    def generate_recommendations_report(self) -> Dict:
        """
        Generate recommendations based on findings
        
        Returns:
            Dictionary with recommendations
        """
        recommendations = {
            "immediate_actions": [],
            "short_term_actions": [],
            "long_term_actions": []
        }
        
        # Organize recommendations by priority
        for finding in self.engagement.findings:
            rec = {
                "finding": finding.title,
                "recommendation": finding.recommendation,
                "severity": finding.severity.name
            }
            
            if finding.severity.value >= 4:  # CRITICAL or HIGH
                recommendations["immediate_actions"].append(rec)
            elif finding.severity.value == 3:  # MEDIUM
                recommendations["short_term_actions"].append(rec)
            else:  # LOW or INFO
                recommendations["long_term_actions"].append(rec)
        
        logger.info("Recommendations report generated")
        return recommendations
    
    def generate_complete_report(self) -> Dict:
        """
        Generate complete assessment report
        
        Returns:
            Dictionary with complete report
        """
        complete_report = {
            "report_date": datetime.now().isoformat(),
            "engagement": {
                "id": self.engagement.engagement_id,
                "client": self.engagement.client_name,
                "test_team": self.engagement.test_team
            },
            "executive_summary": self.generate_executive_summary(),
            "scope": self.generate_scope_report(),
            "methodology": self.generate_methodology_report(),
            "findings": self.generate_findings_report(),
            "recommendations": self.generate_recommendations_report()
        }
        
        self.report_data = complete_report
        logger.info("Complete report generated")
        return complete_report
    
    def _calculate_risk_rating(self) -> str:
        """Calculate overall risk rating"""
        critical_count = len(self.engagement.get_critical_findings())
        total_findings = len(self.engagement.findings)
        
        if critical_count >= 3 or total_findings >= 20:
            return "CRITICAL"
        elif critical_count >= 1 or total_findings >= 10:
            return "HIGH"
        elif total_findings >= 5:
            return "MEDIUM"
        elif total_findings > 0:
            return "LOW"
        else:
            return "MINIMAL"
    
    def _generate_summary_text(self) -> str:
        """Generate summary text"""
        critical = len(self.engagement.get_critical_findings())
        total = len(self.engagement.findings)
        
        summary = f"During this penetration test, {total} vulnerabilities were discovered. "
        summary += f"Of these, {critical} are rated as CRITICAL and require immediate remediation. "
        summary += "See the Findings section for detailed information and recommendations."
        
        return summary
    
    def _format_finding(self, finding) -> Dict:
        """Format a finding for reporting"""
        return {
            "id": finding.id,
            "title": finding.title,
            "description": finding.description,
            "severity": finding.severity.name,
            "affected_component": finding.affected_component,
            "recommendation": finding.recommendation,
            "evidence": finding.evidence,
            "cve_references": finding.cve_references
        }
