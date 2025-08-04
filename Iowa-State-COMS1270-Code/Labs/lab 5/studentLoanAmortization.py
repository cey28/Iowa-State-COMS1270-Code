# Ceylin Telli                      July 10, 2025
# Lab #5 - studentLoanAmortization.py
# This program calculates a monthly loan payment and prints out a full amortization schedule
# showing how the balance decreases over time.

def studentLoanAmortization(principal, yearlyInterestRate, numberOfYears):
    monthlyInterestRate = yearlyInterestRate / 12
    numberOfMonths = numberOfYears * 12

    monthlyPayment = principal * monthlyInterestRate / (1 - (1 + monthlyInterestRate) ** -numberOfMonths)

    balance = principal

    print("\n{:<8} {:<20} {:<20} {:<20} {:<20}".format(
        "Period", "Total Payment Due", "Computed Interest", "Principal Due", "Principal Balance"
    ))

    for month in range(1, numberOfMonths + 1):
        interest = balance * monthlyInterestRate
        principalDue = monthlyPayment - interest
        balance -= principalDue

        if balance < 0:
            balance = 0.0

        print("{:<8} {:<20.2f} {:<20.2f} {:<20.2f} {:<20.2f}".format(
            month, monthlyPayment, interest, principalDue, balance
        ))

def main():
    principal = float(input("Please Input the Principal: "))
    yearlyInterestRate = float(input("Please Input the Yearly Interest (as a decimal, e.g. 0.05): "))
    numberOfYears = int(input("Please Input the Number of Years: "))

    studentLoanAmortization(principal, yearlyInterestRate, numberOfYears)

if __name__ == "__main__":
    main()
