# Penetration Testing Framework Configuration

# Logging Configuration
LOGGING_LEVEL = "INFO"
LOG_FILE = "logs/penetration_test.log"

# Network Testing Configuration
NETWORK_TIMEOUT = 5
PORT_SCAN_TIMEOUT = 2
COMMON_PORTS = [21, 22, 23, 25, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080, 8443]

# Application Testing Configuration
APP_TEST_TIMEOUT = 10
MAX_RETRIES = 3

# Physical Security Assessment
ASSESSMENT_CHECKLIST_ITEMS = [
    "Access Control",
    "Surveillance",
    "Environmental Controls",
    "Data Center Security",
    "Social Engineering"
]

# Report Configuration
REPORT_FORMATS = ["HTML", "JSON", "PDF"]
REPORT_OUTPUT_DIR = "reports"

# OSSTMM Phases
PHASES = [
    "PLANNING",
    "DISCOVERY",
    "ENUMERATION",
    "VULNERABILITY_ANALYSIS",
    "EXPLOITATION",
    "REPORTING"
]

# Severity Levels
SEVERITY_LEVELS = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"]
