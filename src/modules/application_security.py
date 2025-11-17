"""
Application Security Testing Module
Implements application-level penetration testing capabilities
"""

import re
import requests
from typing import List, Dict, Optional
from urllib.parse import urlparse, urljoin
import logging

logger = logging.getLogger(__name__)


class ApplicationSecurityModule:
    """Application security testing module"""
    
    def __init__(self):
        self.session = requests.Session()
        self.findings = []
        
    def test_sql_injection(self, url: str, parameter: str) -> Dict:
        """
        Test for SQL injection vulnerabilities
        
        Args:
            url: Target URL
            parameter: Parameter name to test
            
        Returns:
            Dictionary with SQL injection test results
        """
        results = {
            "url": url,
            "parameter": parameter,
            "vulnerable": False,
            "payloads_tested": []
        }
        
        sql_payloads = [
            "' OR '1'='1",
            "' OR 1=1--",
            "admin' --",
            "' UNION SELECT NULL--"
        ]
        
        for payload in sql_payloads:
            try:
                params = {parameter: payload}
                response = self.session.get(url, params=params, timeout=5)
                
                results["payloads_tested"].append({
                    "payload": payload,
                    "status_code": response.status_code
                })
                
                # Check for SQL error patterns
                if self._check_sql_error_patterns(response.text):
                    results["vulnerable"] = True
                    logger.warning(f"Potential SQL injection found in {parameter}")
                    
            except Exception as e:
                logger.error(f"Error testing SQL injection: {str(e)}")
        
        return results
    
    def test_xss(self, url: str, parameter: str) -> Dict:
        """
        Test for Cross-Site Scripting (XSS) vulnerabilities
        
        Args:
            url: Target URL
            parameter: Parameter name to test
            
        Returns:
            Dictionary with XSS test results
        """
        results = {
            "url": url,
            "parameter": parameter,
            "vulnerable": False,
            "payloads_tested": []
        }
        
        xss_payloads = [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "'\"><script>alert('XSS')</script>",
            "<svg onload=alert('XSS')>"
        ]
        
        for payload in xss_payloads:
            try:
                params = {parameter: payload}
                response = self.session.get(url, params=params, timeout=5)
                
                results["payloads_tested"].append({
                    "payload": payload,
                    "status_code": response.status_code
                })
                
                # Check if payload is reflected in response
                if payload in response.text:
                    results["vulnerable"] = True
                    logger.warning(f"Potential XSS found in {parameter}")
                    
            except Exception as e:
                logger.error(f"Error testing XSS: {str(e)}")
        
        return results
    
    def test_authentication(self, url: str, credentials: Dict) -> Dict:
        """
        Test authentication mechanisms
        
        Args:
            url: Target URL
            credentials: Dictionary with username and password
            
        Returns:
            Dictionary with authentication test results
        """
        results = {
            "url": url,
            "authentication_tested": False,
            "default_credentials_found": False,
            "weak_password_policy": False,
            "findings": []
        }
        
        try:
            # Test default credentials
            default_creds = [
                {"username": "admin", "password": "admin"},
                {"username": "admin", "password": "password"},
                {"username": "test", "password": "test"}
            ]
            
            for cred in default_creds:
                try:
                    response = self.session.post(
                        url,
                        json=cred,
                        timeout=5
                    )
                    
                    if response.status_code == 200:
                        results["default_credentials_found"] = True
                        results["findings"].append({
                            "type": "Default Credentials",
                            "username": cred["username"],
                            "severity": "CRITICAL"
                        })
                        logger.warning(f"Default credentials found: {cred['username']}")
                        
                except Exception as e:
                    logger.debug(f"Error testing credentials: {str(e)}")
            
            results["authentication_tested"] = True
            
        except Exception as e:
            logger.error(f"Error in authentication testing: {str(e)}")
        
        return results
    
    def test_session_management(self, url: str) -> Dict:
        """
        Test session management
        
        Args:
            url: Target URL
            
        Returns:
            Dictionary with session management test results
        """
        results = {
            "url": url,
            "secure_cookies": True,
            "httponly_flag": True,
            "samesite_attribute": True,
            "findings": []
        }
        
        try:
            response = self.session.get(url, timeout=5)
            
            if "Set-Cookie" in response.headers:
                cookies = response.headers.getlist("Set-Cookie") if hasattr(response.headers, 'getlist') else []
                
                for cookie in cookies:
                    if "Secure" not in cookie:
                        results["secure_cookies"] = False
                        results["findings"].append("Cookie missing Secure flag")
                    
                    if "HttpOnly" not in cookie:
                        results["httponly_flag"] = False
                        results["findings"].append("Cookie missing HttpOnly flag")
                    
                    if "SameSite" not in cookie:
                        results["samesite_attribute"] = False
                        results["findings"].append("Cookie missing SameSite attribute")
                
                logger.info(f"Session management check completed for {url}")
            
        except Exception as e:
            logger.error(f"Error testing session management: {str(e)}")
        
        return results
    
    def check_headers(self, url: str) -> Dict:
        """
        Check for security headers
        
        Args:
            url: Target URL
            
        Returns:
            Dictionary with header check results
        """
        required_headers = [
            "X-Content-Type-Options",
            "X-Frame-Options",
            "Strict-Transport-Security",
            "Content-Security-Policy",
            "X-XSS-Protection"
        ]
        
        results = {
            "url": url,
            "present_headers": [],
            "missing_headers": [],
            "findings": []
        }
        
        try:
            response = self.session.get(url, timeout=5)
            
            for header in required_headers:
                if header in response.headers:
                    results["present_headers"].append(header)
                else:
                    results["missing_headers"].append(header)
                    results["findings"].append({
                        "header": header,
                        "status": "missing",
                        "severity": "MEDIUM"
                    })
            
            logger.info(f"Security headers check completed for {url}")
            
        except Exception as e:
            logger.error(f"Error checking headers: {str(e)}")
        
        return results
    
    def _check_sql_error_patterns(self, response_text: str) -> bool:
        """Check for SQL error patterns in response"""
        patterns = [
            r"SQL syntax",
            r"SQLException",
            r"mysql_fetch",
            r"ORA-\d{5}",
            r"PostgreSQL",
            r"ODBC"
        ]
        
        for pattern in patterns:
            if re.search(pattern, response_text, re.IGNORECASE):
                return True
        
        return False
