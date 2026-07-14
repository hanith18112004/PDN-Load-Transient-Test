"""
Test Report Generator
Junior Hardware Test Engineer Assessment
"""

import csv

from config import CSV_FILE

def generate_report():

    total = 0
    passed = 0
    failed = 0

    print("\n==============================")
    print(" PDN TEST REPORT")
    print("==============================")

    with open(CSV_FILE, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            total += 1

            if row["Pass/Fail"] == "PASS":
                passed += 1
            else:
                failed += 1

            print(f"{row['Rail']} : {row['Pass/Fail']}")

    print("\n------------------------------")
    print(f"Total Tests : {total}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")
    print("------------------------------")

    if failed == 0:
        print("Overall Result : PASS")
    else:
        print("Overall Result : FAIL")