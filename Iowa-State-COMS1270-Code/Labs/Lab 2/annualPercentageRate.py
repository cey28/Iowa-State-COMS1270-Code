# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the annual percentage rate (APR) of a loan using a function.

# CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
# CITATION - Author: Investopedia Staff
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def annualPercentageRate(interest_charges, fees, loan_amount, days_in_term):
    # CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
    # CITATION - Author: Investopedia Staff
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return (((interest_charges + fees) / loan_amount) / days_in_term) * 100

def main():
    interest_charges = float(input("Enter the interest charges: "))
    fees = float(input("Enter the fees: "))
    loan_amount = float(input("Enter the loan amount: "))
    days_in_term = float(input("Enter the number of days in the loan term: "))

    apr = annualPercentageRate(interest_charges, fees, loan_amount, days_in_term)
    print("The APR for a loan with interest charges", interest_charges,
          "fees", fees, "loan amount", loan_amount, "and", days_in_term,
          "days in term is", apr)

if __name__ == "__main__":
    main()
