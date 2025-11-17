"""
Command Line Interface for OSSTMM Framework
"""

import argparse
import logging
import sys
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.osstmm.framework import (
    OSSTPTest, Scope, Engagement, SecurityTest, Phase, TestType, Finding, SeverityLevel
)
from src.modules.network_security import NetworkSecurityModule
from src.modules.application_security import ApplicationSecurityModule
from src.modules.physical_security import PhysicalSecurityModule
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_formats import HTMLReporter, JSONReporter, PDFReporter


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/penetration_test.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class PenetrationTestCLI:
    """Command Line Interface for Penetration Testing"""
    
    def __init__(self):
        self.framework = None
        self.engagement = None
        self.network_module = NetworkSecurityModule()
        self.app_module = ApplicationSecurityModule()
        self.physical_module = PhysicalSecurityModule()
    
    def create_engagement(self, args):
        """Create a new engagement"""
        try:
            scope = Scope(
                target_hosts=args.hosts.split(',') if args.hosts else [],
                target_networks=args.networks.split(',') if args.networks else [],
                target_applications=args.applications.split(',') if args.applications else [],
                test_types=[TestType[t.upper()] for t in (args.test_types.split(',') if args.test_types else [])]
            )
            
            self.engagement = Engagement(
                engagement_id=args.engagement_id,
                client_name=args.client,
                start_date=datetime.now().isoformat(),
                end_date=args.end_date or "TBD",
                scope=scope,
                test_team=args.team.split(',') if args.team else [],
                objective=args.objective or ""
            )
            
            self.framework = OSSTPTest(self.engagement)
            logger.info(f"Engagement created: {args.engagement_id}")
            print(f"✓ Engagement '{args.engagement_id}' created successfully")
            
        except Exception as e:
            logger.error(f"Error creating engagement: {str(e)}")
            print(f"✗ Error creating engagement: {str(e)}")
    
    def run_network_scan(self, args):
        """Run network security tests"""
        if not self.engagement:
            print("✗ No engagement created. Use 'create-engagement' first.")
            return
        
        try:
            if args.ping_sweep:
                print(f"\n[*] Performing ping sweep on {args.ping_sweep}...")
                hosts = self.network_module.ping_sweep(args.ping_sweep)
                print(f"[+] Found {len(hosts)} live hosts: {hosts}")
            
            if args.port_scan and args.ports:
                target = args.port_scan
                ports = [int(p) for p in args.ports.split(',')]
                print(f"\n[*] Scanning ports {ports} on {target}...")
                results = self.network_module.port_scan(target, ports)
                print(f"[+] Open ports: {results['open_ports']}")
                print(f"[+] Closed ports: {results['closed_ports']}")
            
            if args.service_enum:
                target, port = args.service_enum.split(':')
                port = int(port)
                print(f"\n[*] Enumerating service on {target}:{port}...")
                service_info = self.network_module.service_enumeration(target, port)
                print(f"[+] Service: {service_info['service']}")
            
            print("✓ Network scan completed")
            logger.info("Network security tests completed")
            
        except Exception as e:
            logger.error(f"Error in network scan: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def run_app_scan(self, args):
        """Run application security tests"""
        if not self.engagement:
            print("✗ No engagement created. Use 'create-engagement' first.")
            return
        
        try:
            if args.test_xss:
                print(f"\n[*] Testing XSS on {args.test_xss}...")
                results = self.app_module.test_xss(args.test_xss, args.parameter or "q")
                if results['vulnerable']:
                    print(f"[!] XSS vulnerability found!")
                    finding = Finding(
                        id=f"XSS-{datetime.now().timestamp()}",
                        title="Cross-Site Scripting (XSS)",
                        description="XSS vulnerability discovered",
                        severity=SeverityLevel.HIGH,
                        affected_component=args.test_xss,
                        recommendation="Implement input validation and output encoding"
                    )
                    self.engagement.add_finding(finding)
                else:
                    print("[+] No XSS vulnerability found")
            
            if args.check_headers:
                print(f"\n[*] Checking security headers on {args.check_headers}...")
                results = self.app_module.check_headers(args.check_headers)
                print(f"[+] Present headers: {results['present_headers']}")
                print(f"[-] Missing headers: {results['missing_headers']}")
            
            print("✓ Application scan completed")
            logger.info("Application security tests completed")
            
        except Exception as e:
            logger.error(f"Error in app scan: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def run_physical_assessment(self, args):
        """Run physical security assessment"""
        if not self.engagement:
            print("✗ No engagement created. Use 'create-engagement' first.")
            return
        
        try:
            if args.assess_location:
                print(f"\n[*] Assessing physical security at {args.assess_location}...")
                
                access_control = self.physical_module.assess_access_control(args.assess_location)
                print(f"[+] Access control assessment: {len(access_control['findings'])} items checked")
                
                surveillance = self.physical_module.assess_surveillance(args.assess_location)
                print(f"[+] Surveillance assessment: {len(surveillance['findings'])} items checked")
                
                env_controls = self.physical_module.assess_environmental_controls(args.assess_location)
                print(f"[+] Environmental controls assessment: {len(env_controls['findings'])} items checked")
            
            print("✓ Physical assessment completed")
            logger.info("Physical security assessment completed")
            
        except Exception as e:
            logger.error(f"Error in physical assessment: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def generate_report(self, args):
        """Generate assessment report"""
        if not self.engagement:
            print("✗ No engagement created.")
            return
        
        try:
            print(f"\n[*] Generating {args.format} report...")
            
            report_generator = ReportGenerator(self.engagement)
            report_data = report_generator.generate_complete_report()
            
            output_dir = Path("reports")
            output_dir.mkdir(exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            if args.format.lower() == "html":
                output_file = output_dir / f"report_{timestamp}.html"
                HTMLReporter.generate(report_data, str(output_file))
                print(f"✓ HTML report saved to {output_file}")
            
            elif args.format.lower() == "json":
                output_file = output_dir / f"report_{timestamp}.json"
                JSONReporter.generate(report_data, str(output_file))
                print(f"✓ JSON report saved to {output_file}")
            
            elif args.format.lower() == "pdf":
                output_file = output_dir / f"report_{timestamp}.pdf"
                PDFReporter.generate(report_data, str(output_file))
                print(f"✓ PDF report saved to {output_file}")
            
            logger.info(f"Report generated: {output_file}")
            
        except Exception as e:
            logger.error(f"Error generating report: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def show_engagement_info(self, args):
        """Display engagement information"""
        if not self.engagement:
            print("✗ No engagement created.")
            return
        
        print(f"\n=== Engagement Information ===")
        print(f"ID: {self.engagement.engagement_id}")
        print(f"Client: {self.engagement.client_name}")
        print(f"Start Date: {self.engagement.start_date}")
        print(f"Status: {self.engagement.status}")
        print(f"Total Findings: {len(self.engagement.findings)}")
        print(f"Critical Findings: {len(self.engagement.get_critical_findings())}")
        
        if self.framework:
            stats = self.framework.get_statistics()
            print(f"\nTest Statistics:")
            print(f"  Total Tests: {stats['total_tests']}")
            print(f"  Completed: {stats['completed_tests']}")
            print(f"  Pending: {stats['pending_tests']}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="OSSTMM-based Penetration Testing Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create engagement
  python main.py create-engagement --engagement-id PENTEST001 --client "ACME Corp" \\
    --hosts "192.168.1.1,192.168.1.2" --test-types network,application
  
  # Run network scan
  python main.py network-scan --ping-sweep "192.168.1.0/24"
  
  # Generate report
  python main.py generate-report --format html
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Create engagement command
    create_eng = subparsers.add_parser('create-engagement', help='Create new engagement')
    create_eng.add_argument('--engagement-id', required=True, help='Engagement ID')
    create_eng.add_argument('--client', required=True, help='Client name')
    create_eng.add_argument('--hosts', help='Target hosts (comma-separated)')
    create_eng.add_argument('--networks', help='Target networks (comma-separated)')
    create_eng.add_argument('--applications', help='Target applications (comma-separated)')
    create_eng.add_argument('--test-types', help='Test types (network,application,physical,wireless,social_engineering)')
    create_eng.add_argument('--team', help='Test team members (comma-separated)')
    create_eng.add_argument('--objective', help='Test objective')
    create_eng.add_argument('--end-date', help='Test end date')
    
    # Network scan command
    net_scan = subparsers.add_parser('network-scan', help='Run network security tests')
    net_scan.add_argument('--ping-sweep', help='Ping sweep CIDR network')
    net_scan.add_argument('--port-scan', help='Target for port scanning')
    net_scan.add_argument('--ports', help='Ports to scan (comma-separated)')
    net_scan.add_argument('--service-enum', help='Service enumeration target:port')
    
    # Application scan command
    app_scan = subparsers.add_parser('app-scan', help='Run application security tests')
    app_scan.add_argument('--test-xss', help='Test URL for XSS')
    app_scan.add_argument('--test-sql', help='Test URL for SQL injection')
    app_scan.add_argument('--check-headers', help='Check security headers on URL')
    app_scan.add_argument('--parameter', help='Parameter name to test')
    
    # Physical assessment command
    phys_assess = subparsers.add_parser('physical-assess', help='Run physical security assessment')
    phys_assess.add_argument('--assess-location', help='Location to assess')
    
    # Generate report command
    gen_report = subparsers.add_parser('generate-report', help='Generate assessment report')
    gen_report.add_argument('--format', choices=['html', 'json', 'pdf'], default='html', 
                           help='Report format (default: html)')
    
    # Show info command
    show_info = subparsers.add_parser('show-engagement', help='Show engagement information')
    
    args = parser.parse_args()
    
    cli = PenetrationTestCLI()
    
    # Route commands
    if args.command == 'create-engagement':
        cli.create_engagement(args)
    elif args.command == 'network-scan':
        cli.run_network_scan(args)
    elif args.command == 'app-scan':
        cli.run_app_scan(args)
    elif args.command == 'physical-assess':
        cli.run_physical_assessment(args)
    elif args.command == 'generate-report':
        cli.generate_report(args)
    elif args.command == 'show-engagement':
        cli.show_engagement_info(args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
