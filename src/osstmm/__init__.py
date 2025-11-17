"""
OSSTMM (Open Source Security Testing Methodology Manual) Framework
This module provides a comprehensive penetration testing framework based on OSSTMM principles.
"""

__version__ = "1.0.0"
__author__ = "Security Team"
__description__ = "Python Penetration Testing Application based on OSSTMM"

from .framework import OSSTPTest, Scope, Engagement, SecurityTest

__all__ = ['OSSTPTest', 'Scope', 'Engagement', 'SecurityTest']
