# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code estimates the square root of a number using an iterative approximation method.

# CITATION - URL: https://www.cuemath.com/algebra/square-root-of-2/
# CITATION - Author: Cuemath
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def sqrtIter(x, iterations):
    y = (x + 1) / 2  # Initial guess
    for _ in range(iterations):
        y = ((x / y) + y) / 2
    return y

def main():
    x = int(input("Enter the number to estimate the square root of: "))
    iterations = int(input("Enter the number of iterations: "))

    answer = sqrtIter(x, iterations)
    print("The answer is:", answer)

if __name__ == "__main__":
    main()
