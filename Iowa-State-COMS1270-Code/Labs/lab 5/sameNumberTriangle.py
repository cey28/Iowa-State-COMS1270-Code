# Ceylin Telli                      July 10, 2025
# Lab #5 - sameNumberTriangle.py
# This program prints a triangle where each row contains the same number repeated.

def sameNumberTriangle(num):
    for i in range(1, num + 1):
        row = (str(i) + " ") * i
        print(row.strip())

def main():
    num = int(input("Enter the number of rows for the triangle: "))
    sameNumberTriangle(num)

if __name__ == "__main__":
    main()
