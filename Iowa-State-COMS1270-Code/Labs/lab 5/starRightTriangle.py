# Ceylin Telli                      July 10, 2025
# Lab #5 - starRightTriangle.py
# This program prints a right triangle made of stars with a height specified by the user.

def starRightTriangle(num):
    for i in range(1, num + 1):
        print("*" * i)

def main():
    num = int(input("Enter the number of rows for the triangle: "))
    starRightTriangle(num)

if __name__ == "__main__":
    main()
