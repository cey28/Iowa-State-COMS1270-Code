# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the total compound amount based on principal, rate, and time.

# CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
# CITATION - Author: Investopedia Staff
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def compoundAmount(principal, rate, number_compounds, time):
    # CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
    # CITATION - Author: Investopedia Staff
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return principal * (1 + (rate / 100) / number_compounds) ** (number_compounds * time)

def main():
    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the interest rate (as a percentage, no % sign): "))
    number_compounds = float(input("Enter the number of times interest compounds per year: "))
    time = float(input("Enter the number of years: "))

    accrued_amount = compoundAmount(principal, rate, number_compounds, time)
    print("The compound amount for principal", principal, "at", rate, "% interest, compounded",
          number_compounds, "times per year for", time, "years is", accrued_amount)

if __name__ == "__main__":
    main()
