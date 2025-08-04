# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates electric current using voltage and resistance via Ohm's Law.

# CITATION - URL: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/ohms-law/
# CITATION - Author: All About Circuits
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def calculateCurrent(voltage, resistance):
    # CITATION - URL: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/ohms-law/
    # CITATION - Author: All About Circuits
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return voltage / resistance

def main():
    voltage = float(input("Enter the voltage in volts (V): "))
    resistance = float(input("Enter the resistance in ohms (Ω): "))
    current = calculateCurrent(voltage, resistance)
    print("The current with voltage", voltage, "V and resistance",
          resistance, "ohms is", current, "amperes")

if __name__ == "__main__":
    main()
