# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates voltage using current and resistance via Ohm's Law.

# CITATION - URL: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/ohms-law/
# CITATION - Author: All About Circuits
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def calculateVoltage(current, resistance):
    # CITATION - URL: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/ohms-law/
    # CITATION - Author: All About Circuits
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return current * resistance

def main():
    current = float(input("Enter the current in amperes (A): "))
    resistance = float(input("Enter the resistance in ohms (Ω): "))
    voltage = calculateVoltage(current, resistance)
    print("The voltage with current", current, "A and resistance",
          resistance, "ohms is", voltage, "volts")

if __name__ == "__main__":
    main()
