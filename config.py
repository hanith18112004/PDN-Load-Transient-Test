# ============================================================
# PDN Load Transient Test Configuration
# Junior Hardware Test Engineer Assessment
# ============================================================

# Input Supply
INPUT_VOLTAGE = 5.0          # Volts
CURRENT_LIMIT = 3.0          # Amps

# Output Rail Specifications
OUTPUT_RAILS = {
    "3V6": {"voltage": 3.6, "max_current": 2.5},
    "1V8": {"voltage": 1.8, "max_current": 3.0},
    "3V3": {"voltage": 3.3, "max_current": 3.0},
    "2V5": {"voltage": 2.5, "max_current": 1.5},
}

# Ripple Specification
MAX_RIPPLE = 0.05     # 50 mV

# Output Folder
OUTPUT_FOLDER = "output"

# CSV File
CSV_FILE = "output/measurements.csv"