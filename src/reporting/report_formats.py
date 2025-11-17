"""
Report Format Generators (HTML, JSON, PDF)
"""

import json
from typing import Dict
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class HTMLReporter:
    """Generate HTML format reports"""
    
    @staticmethod
    def generate(report_data: Dict, output_path: str) -> None:
        """
        Generate HTML report
        
        Args:
            report_data: Report dictionary
            output_path: Path to save HTML report
        """
        html_content = HTMLReporter._build_html(report_data)
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            logger.info(f"HTML report saved to {output_path}")
        except Exception as e:
            logger.error(f"Error saving HTML report: {str(e)}")
    
    @staticmethod
    def _build_html(report_data: Dict) -> str:
        """Build HTML content"""
        engagement = report_data.get("engagement", {})
        findings = report_data.get("findings", {})
        exec_summary = report_data.get("executive_summary", {})
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Security Assessment Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
                .header {{ background-color: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
                .section {{ background-color: white; margin: 20px 0; padding: 20px; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                .critical {{ color: #c0392b; font-weight: bold; }}
                .high {{ color: #e74c3c; font-weight: bold; }}
                .medium {{ color: #f39c12; font-weight: bold; }}
                .low {{ color: #27ae60; font-weight: bold; }}
                table {{ width: 100%; border-collapse: collapse; }}
                th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
                th {{ background-color: #34495e; color: white; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Security Assessment Report</h1>
                <p>Client: {engagement.get('client', 'N/A')}</p>
                <p>Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="section">
                <h2>Executive Summary</h2>
                <p>{exec_summary.get('executive_summary', 'N/A')}</p>
                <p><strong>Risk Rating:</strong> <span class="{exec_summary.get('risk_rating', 'LOW').lower()}">{exec_summary.get('risk_rating', 'N/A')}</span></p>
                <p><strong>Total Findings:</strong> {exec_summary.get('total_findings', 0)}</p>
                <p><strong>Critical Findings:</strong> {exec_summary.get('critical_findings', 0)}</p>
            </div>
            
            <div class="section">
                <h2>Findings Summary</h2>
                <table>
                    <tr>
                        <th>Severity</th>
                        <th>Count</th>
                    </tr>
        """
        
        for severity, data in findings.get("by_severity", {}).items():
            html += f"""
                    <tr>
                        <td class="{severity.lower()}">{severity}</td>
                        <td>{data.get('count', 0)}</td>
                    </tr>
            """
        
        html += """
                </table>
            </div>
            
            <div class="section">
                <h2>Detailed Findings</h2>
        """
        
        for severity, data in findings.get("by_severity", {}).items():
            if data.get("findings"):
                html += f"<h3>{severity} Findings</h3>"
                for finding in data["findings"]:
                    html += f"""
                    <div style="margin: 15px 0; padding: 10px; border-left: 4px solid #3498db;">
                        <h4>{finding.get('title', 'N/A')}</h4>
                        <p><strong>Description:</strong> {finding.get('description', 'N/A')}</p>
                        <p><strong>Affected Component:</strong> {finding.get('affected_component', 'N/A')}</p>
                        <p><strong>Recommendation:</strong> {finding.get('recommendation', 'N/A')}</p>
                    </div>
                    """
        
        html += """
            </div>
            
            <footer style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; text-align: center; color: #7f8c8d;">
                <p>This report is confidential and intended only for the authorized recipient.</p>
            </footer>
        </body>
        </html>
        """
        
        return html


class JSONReporter:
    """Generate JSON format reports"""
    
    @staticmethod
    def generate(report_data: Dict, output_path: str) -> None:
        """
        Generate JSON report
        
        Args:
            report_data: Report dictionary
            output_path: Path to save JSON report
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(report_data, f, indent=4, default=str)
            logger.info(f"JSON report saved to {output_path}")
        except Exception as e:
            logger.error(f"Error saving JSON report: {str(e)}")


class PDFReporter:
    """Generate PDF format reports"""
    
    @staticmethod
    def generate(report_data: Dict, output_path: str) -> None:
        """
        Generate PDF report (requires reportlab)
        
        Args:
            report_data: Report dictionary
            output_path: Path to save PDF report
        """
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
            from reportlab.lib import colors
            
            # Create PDF document
            doc = SimpleDocTemplate(output_path, pagesize=letter)
            elements = []
            styles = getSampleStyleSheet()
            
            # Title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#2c3e50'),
                spaceAfter=30,
                alignment=1  # Center alignment
            )
            
            elements.append(Paragraph("Security Assessment Report", title_style))
            elements.append(Spacer(1, 0.3*inch))
            
            # Executive Summary
            engagement = report_data.get("engagement", {})
            elements.append(Paragraph(f"Client: {engagement.get('client', 'N/A')}", styles['Normal']))
            elements.append(Paragraph(f"Report Date: {datetime.now().strftime('%Y-%m-%d')}", styles['Normal']))
            elements.append(Spacer(1, 0.3*inch))
            
            # Findings Summary
            exec_summary = report_data.get("executive_summary", {})
            elements.append(Paragraph("Executive Summary", styles['Heading2']))
            elements.append(Paragraph(exec_summary.get('executive_summary', 'N/A'), styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
            
            # Build and save PDF
            doc.build(elements)
            logger.info(f"PDF report saved to {output_path}")
            
        except ImportError:
            logger.warning("reportlab not installed. PDF generation skipped. Install with: pip install reportlab")
        except Exception as e:
            logger.error(f"Error saving PDF report: {str(e)}")
