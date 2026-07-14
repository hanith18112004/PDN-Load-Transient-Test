# PDN Load Transient Test Automation

## Overview

This project automates the load transient testing of a satellite Power Distribution Network (PDN) using Python, PyVISA and SCPI commands.

The automation performs:

- Instrument initialization
- Power supply configuration
- Electronic load control
- Voltage measurement
- Oscilloscope waveform capture
- CSV logging
- Pass/Fail evaluation
- Automatic test report generation

---

## Instruments Used

- Keithley 2230-30-1 Programmable DC Power Supply
- Keithley 2380 Electronic Load
- Keysight DSOX6004A Oscilloscope
- Keithley DMM6500 Digital Multimeter

---

## Project Structure

```
PDN-Load-Transient-Test

│─ main.py
│─ config.py
│─ instruments.py
│─ test_sequence.py
│─ report.py
│─ requirements.txt
│─ README.md

└─ output
     ├─ measurements.csv
     └─ waveforms
```

---

## Installation

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python main.py
```

---

## Output

The automation generates:

- CSV measurement log
- Pass/Fail status
- Test summary report
- Oscilloscope waveform captures

---

## Author

Hanith Vishal J.

Junior Hardware Test Engineer Assessment