"""
Network Security Testing Module
Implements network-level penetration testing capabilities
"""

import socket
import subprocess
import ipaddress
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class NetworkSecurityModule:
    """Network security testing module"""
    
    def __init__(self):
        self.scan_results = {}
        self.discovered_hosts = []
        
    def port_scan(self, target: str, ports: List[int]) -> Dict:
        """
        Scan specified ports on target host
        
        Args:
            target: Target IP or hostname
            ports: List of ports to scan
            
        Returns:
            Dictionary with port status
        """
        results = {
            "target": target,
            "open_ports": [],
            "closed_ports": [],
            "filtered_ports": []
        }
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((target, port))
                
                if result == 0:
                    results["open_ports"].append(port)
                    logger.info(f"Port {port} open on {target}")
                else:
                    results["closed_ports"].append(port)
                    
                sock.close()
            except socket.timeout:
                results["filtered_ports"].append(port)
                logger.warning(f"Port {port} filtered on {target}")
            except Exception as e:
                logger.error(f"Error scanning port {port}: {str(e)}")
        
        return results
    
    def ping_sweep(self, network: str) -> List[str]:
        """
        Perform a ping sweep to discover live hosts
        
        Args:
            network: Network in CIDR notation (e.g., 192.168.1.0/24)
            
        Returns:
            List of responsive IP addresses
        """
        live_hosts = []
        
        try:
            network_obj = ipaddress.ip_network(network, strict=False)
            
            for ip in network_obj.hosts():
                try:
                    result = subprocess.run(
                        ["ping", "-n", "1", str(ip)],
                        capture_output=True,
                        timeout=2
                    )
                    if result.returncode == 0:
                        live_hosts.append(str(ip))
                        logger.info(f"Host {ip} is alive")
                except Exception as e:
                    logger.debug(f"Could not reach {ip}: {str(e)}")
        except ValueError as e:
            logger.error(f"Invalid network format: {str(e)}")
        
        self.discovered_hosts = live_hosts
        return live_hosts
    
    def service_enumeration(self, target: str, port: int) -> Dict:
        """
        Enumerate services running on a specific port
        
        Args:
            target: Target IP or hostname
            port: Target port
            
        Returns:
            Dictionary with service information
        """
        service_info = {
            "target": target,
            "port": port,
            "service": "unknown",
            "version": None,
            "banner": None
        }
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            sock.connect((target, port))
            
            # Attempt to retrieve banner
            sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
            banner = sock.recv(1024).decode('utf-8', errors='ignore')
            
            service_info["banner"] = banner[:200]
            
            # Basic service identification
            if "HTTP" in banner:
                service_info["service"] = "HTTP"
            elif "SSH" in banner:
                service_info["service"] = "SSH"
            elif "FTP" in banner:
                service_info["service"] = "FTP"
            
            sock.close()
            logger.info(f"Service on {target}:{port} identified as {service_info['service']}")
            
        except Exception as e:
            logger.error(f"Error enumerating service: {str(e)}")
        
        return service_info
    
    def check_ssl_tls(self, target: str, port: int = 443) -> Dict:
        """
        Check SSL/TLS configuration
        
        Args:
            target: Target IP or hostname
            port: Target port (default 443)
            
        Returns:
            Dictionary with SSL/TLS information
        """
        ssl_info = {
            "target": target,
            "port": port,
            "ssl_enabled": False,
            "certificate_info": None,
            "vulnerabilities": []
        }
        
        try:
            import ssl
            context = ssl.create_default_context()
            
            with socket.create_connection((target, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=target) as ssock:
                    cert = ssock.getpeercert()
                    ssl_info["ssl_enabled"] = True
                    ssl_info["certificate_info"] = cert
                    
                    # Check for weak protocols
                    protocol = ssock.version()
                    if protocol in ["SSLv2", "SSLv3", "TLSv1.0"]:
                        ssl_info["vulnerabilities"].append(f"Weak protocol: {protocol}")
                    
                    logger.info(f"SSL/TLS enabled on {target}:{port} using {protocol}")
                    
        except Exception as e:
            logger.debug(f"SSL/TLS check failed: {str(e)}")
        
        return ssl_info
    
    def common_vulnerability_check(self, target: str) -> Dict:
        """
        Check for common network vulnerabilities
        
        Args:
            target: Target IP or hostname
            
        Returns:
            Dictionary with vulnerability findings
        """
        findings = {
            "target": target,
            "vulnerabilities": []
        }
        
        # Check for common weak ports
        weak_ports = {23: "Telnet", 21: "FTP", 25: "SMTP"}
        
        for port, service in weak_ports.items():
            result = self.port_scan(target, [port])
            if result["open_ports"]:
                findings["vulnerabilities"].append({
                    "type": "Insecure Protocol",
                    "service": service,
                    "port": port,
                    "severity": "HIGH"
                })
        
        return findings
