# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates resistance using voltage and current via Ohm's Law.

# CITATION - URL: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/ohms-law/
# CITATION - Author: All About Circuits
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def calculateResistance(voltage, current):
    # CITATION - URL: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/ohms-law/
    # CITATION - Author: All About Circuits
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return voltage / current

def main():
    voltage = float(input("Enter the voltage in volts (V): "))
    current = float(input("Enter the current in amperes (A): "))
    resistance = calculateResistance(voltage, current)
    print("The resistance with voltage", voltage,
          "V and current", current, "A is", resistance, "ohms")

if __name__ == "__main__":
    main()
