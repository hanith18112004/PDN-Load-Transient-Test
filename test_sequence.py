"""
Automated Load Transient Test Sequence
Junior Hardware Test Engineer Assessment
"""

import csv
from datetime import datetime
from instruments import InstrumentManager
from config import OUTPUT_RAILS, CSV_FILE

def run_test():

    manager = InstrumentManager()

    # Connect to all instruments
    manager.connect_instruments()

    # Configure power supply
    manager.configure_power_supply()

    with open(CSV_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Rail",
            "Measured Voltage (V)",
            "Pass/Fail"
        ])

	# Start testing each output rail
        for rail, values in OUTPUT_RAILS.items():

            print(f"\nTesting {rail}")

            manager.configure_electronic_load(values["max_current"])

            voltage = float(manager.measure_voltage())

            manager.capture_waveform()

            tolerance = values["voltage"] * 0.05

            if abs(voltage - values["voltage"]) <= tolerance:
                status = "PASS"
            else:
                status = "FAIL"

            writer.writerow([
                datetime.now(),
                rail,
                voltage,
                status
            ])

            print(f"{rail} : {status}")

    manager.disconnect()

    print("\nTesting Completed Successfully.")