# Development Guide - OSSTMM Penetration Testing Framework

## Overview
This guide helps developers understand the framework architecture and how to extend it with new capabilities.

## Architecture

```
OSSTMM Framework
├── Core Framework (osstmm/)
│   └── Manages phases, engagements, findings
├── Testing Modules (modules/)
│   ├── Network Module (port scan, service enum, etc.)
│   ├── Application Module (web app testing)
│   └── Physical Module (physical security assessment)
└── Reporting System (reporting/)
    ├── Report Generation (findings, scope, recommendations)
    └── Export Formats (HTML, JSON, PDF)
```

## Key Design Patterns

### 1. Dataclass-Based Domain Models
```python
@dataclass
class Finding:
    id: str
    title: str
    # ... more fields
```

### 2. Enum-Based Type Safety
```python
class Phase(Enum):
    PLANNING = "planning"
    DISCOVERY = "discovery"
    # ... more phases
```

### 3. Module-Based Organization
Each testing domain (network, application, physical) is a separate module with:
- Configuration options
- Core testing methods
- Result aggregation

## Extending the Framework

### Adding a New Test Module

1. Create new file in `src/modules/`:
```python
# src/modules/wireless_security.py
import logging

logger = logging.getLogger(__name__)

class WirelessSecurityModule:
    def __init__(self):
        self.findings = []
    
    def test_wifi_encryption(self, ssid: str) -> Dict:
        """Test wireless encryption strength"""
        results = {
            'ssid': ssid,
            'encryption': 'WPA2',
            'vulnerabilities': []
        }
        # Implementation
        return results
    
    def test_wifi_default_credentials(self, ssid: str) -> Dict:
        """Test for default wireless credentials"""
        # Implementation
        pass
```

2. Update `src/modules/__init__.py`:
```python
from .wireless_security import WirelessSecurityModule

__all__ = ['WirelessSecurityModule', ...]
```

3. Update TestType enum in `framework.py`:
```python
class TestType(Enum):
    WIRELESS = "wireless"  # Add this
```

4. Add to CLI in `main.py`:
```python
wireless_module = WirelessSecurityModule()
# Add wireless-scan subcommand
```

### Adding a New Report Format

1. Create exporter class in `src/reporting/report_formats.py`:
```python
class XMLReporter:
    @staticmethod
    def generate(report_data: Dict, output_path: str) -> None:
        """Generate XML format report"""
        try:
            xml_content = XMLReporter._build_xml(report_data)
            with open(output_path, 'w') as f:
                f.write(xml_content)
            logger.info(f"XML report saved to {output_path}")
        except Exception as e:
            logger.error(f"Error saving XML report: {str(e)}")
    
    @staticmethod
    def _build_xml(report_data: Dict) -> str:
        """Build XML content"""
        # Implementation
        pass
```

2. Update report_formats.py __init__.py or main.py to include the new reporter.

### Adding New Severity or Phase Types

1. Update enums in `framework.py`:
```python
class SeverityLevel(Enum):
    CRITICAL = 5
    HIGH = 4
    # Add new levels as needed

class Phase(Enum):
    # Add new phases following the OSSTMM methodology
```

2. Update reporting logic to handle new types.

## Testing

### Running Unit Tests
```bash
python -m pytest tests/
```

### Creating New Tests
```python
# tests/test_wireless.py
import unittest
from src.modules.wireless_security import WirelessSecurityModule

class TestWirelessModule(unittest.TestCase):
    def setUp(self):
        self.wireless_module = WirelessSecurityModule()
    
    def test_wifi_encryption(self):
        result = self.wireless_module.test_wifi_encryption("TestSSID")
        self.assertIn('encryption', result)
```

## Configuration Management

### Application Settings
Edit `config/config.py`:
```python
# Add new configuration
WIRELESS_TIMEOUT = 10
WIFI_SCAN_RETRIES = 3
```

### Using Configuration
```python
from config.config import WIRELESS_TIMEOUT

timeout = WIRELESS_TIMEOUT
```

## Logging Best Practices

```python
import logging

logger = logging.getLogger(__name__)

# Log at appropriate levels
logger.debug("Debug information")
logger.info("Important information")
logger.warning("Warning information")
logger.error("Error information")
logger.critical("Critical error")
```

## Code Organization

### File Structure
- Keep modules focused on single responsibility
- Use clear naming conventions
- Include docstrings for all public methods
- Use type hints for function signatures

### Module Template
```python
"""
Module description
"""

import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


class ModuleName:
    """Module description"""
    
    def __init__(self):
        """Initialize module"""
        self.results = {}
    
    def method_name(self, param: str) -> Dict:
        """
        Method description
        
        Args:
            param: Parameter description
            
        Returns:
            Dictionary with results
        """
        try:
            # Implementation
            logger.info("Operation completed")
            return {"status": "success"}
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            raise
```

## Integration Points

### CLI Integration
Add commands in `main.py`:
```python
# In main() function
parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest='command')

# Add new subcommand
wireless = subparsers.add_parser('wireless-scan')
wireless.add_argument('--test-encryption', help='Test WiFi encryption')
```

### Report Integration
Generate findings for reports:
```python
finding = Finding(
    id="WIFI-001",
    title="Weak WiFi Encryption",
    description="WiFi network uses outdated WEP encryption",
    severity=SeverityLevel.HIGH,
    affected_component="Wireless Network",
    recommendation="Upgrade to WPA3 encryption"
)
engagement.add_finding(finding)
```

## Performance Considerations

### Timeout Management
```python
socket.settimeout(5)  # Set appropriate timeouts
try:
    # Network operations
except socket.timeout:
    logger.warning("Operation timed out")
```

### Error Handling
Always wrap risky operations:
```python
try:
    result = perform_test()
except SpecificException as e:
    logger.error(f"Specific error: {e}")
except Exception as e:
    logger.error(f"Unexpected error: {e}")
```

## Documentation

### Adding Documentation
1. Update README.md for user-facing features
2. Add docstrings to code
3. Update API_REFERENCE.md for API changes
4. Create examples in examples.py

### Docstring Format
```python
def test_something(param: str) -> Dict:
    """
    Short description
    
    Longer description explaining what the function does
    and any important details.
    
    Args:
        param: Parameter description
        
    Returns:
        Dictionary with keys:
            - key1: Description
            - key2: Description
            
    Raises:
        SpecificException: When specific condition occurs
    """
```

## Quality Standards

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Keep functions small and focused
- Use type hints

### Testing
- Write tests for new functionality
- Aim for > 80% code coverage
- Test both success and failure cases
- Use descriptive test names

### Documentation
- Update docs when adding features
- Include examples
- Document breaking changes
- Keep API_REFERENCE.md current

## Deployment Checklist

Before releasing new version:
- [ ] All tests passing
- [ ] Code follows PEP 8 style
- [ ] Documentation updated
- [ ] Examples work correctly
- [ ] No console errors or warnings
- [ ] Logging is appropriate
- [ ] Performance is acceptable
- [ ] Security considerations addressed

## Common Tasks

### Add New Finding Type
1. Update Finding dataclass if needed
2. Add to reporting logic
3. Update report templates

### Add New Test Type
1. Add to TestType enum
2. Create corresponding module
3. Add CLI command
4. Add tests
5. Update documentation

### Add New Report Section
1. Add method to ReportGenerator
2. Add export to report formatters
3. Update report templates
4. Add to complete_report()

## Troubleshooting

### Issue: Tests not found
- Ensure test file is in `tests/` directory
- Name test file `test_*.py`
- Name test classes `Test*`
- Name test methods `test_*`

### Issue: Import errors
- Check `__init__.py` files exist
- Verify import paths
- Run from project root

### Issue: Logging not appearing
- Check logging configuration
- Verify logger name matches module
- Check log level is set appropriately

## Resources

- OSSTMM: http://www.isecom.org/
- Python Style Guide: https://pep8.org/
- Type Hints: https://docs.python.org/3/library/typing.html
- Logging: https://docs.python.org/3/library/logging.html

## Contributing

1. Create feature branch
2. Make changes
3. Add tests
4. Update documentation
5. Submit for review

## Version History

- v1.0.0 - Initial release with core framework and three testing modules
