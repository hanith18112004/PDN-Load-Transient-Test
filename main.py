"""
Main Program
PDN Load Transient Test Automation
"""

from test_sequence import run_test
from report import generate_report

def main():

    print("=" * 55)
    print(" PDN LOAD TRANSIENT TEST AUTOMATION ")
    print("=" * 55)

    try:
        run_test()
        generate_report()
        print("\nAutomation Completed Successfully.")

    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()