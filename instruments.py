"""
Instrument Control Module
Junior Hardware Test Engineer Assessment
"""

import pyvisa

class InstrumentManager:

    def __init__(self):
        self.rm = pyvisa.ResourceManager()

        # Instrument VISA Addresses (Example)
        self.power_supply = None
        self.electronic_load = None
        self.oscilloscope = None
        self.dmm = None

    def connect_instruments(self):

        self.power_supply = self.rm.open_resource("USB0::POWER_SUPPLY")
        self.electronic_load = self.rm.open_resource("USB0::ELOAD")
        self.oscilloscope = self.rm.open_resource("USB0::OSC")
        self.dmm = self.rm.open_resource("USB0::DMM")

        print("All instruments connected successfully.")

    def configure_power_supply(self):

        self.power_supply.write("VOLT 5")
        self.power_supply.write("CURR 3")
        self.power_supply.write("OUTP ON")

    def configure_electronic_load(self, current):

        self.electronic_load.write(f"CURR {current}")
        self.electronic_load.write("INPUT ON")

    def measure_voltage(self):

        return self.dmm.query("MEAS:VOLT?")

    def capture_waveform(self):

        self.oscilloscope.write(":DIGITIZE")
        print("Waveform captured.")

    def disconnect(self):

        self.power_supply.close()
        self.electronic_load.close()
        self.oscilloscope.close()
        self.dmm.close()

        print("All instruments disconnected.")