# Ceylin Telli                      July 10, 2025
# Lab #5 - numberPyramid.py
# This program prints a centered number pyramid based on the number of rows given by the user.

def numberPyramid(num):
    for i in range(1, num + 1):
        spaces = " " * (num - i)
        numbers = ""
        for j in range(1, i + 1):
            numbers += str(j) + " "
        print(spaces + numbers.strip())

def main():
    num = int(input("Enter the number of rows for the pyramid: "))
    numberPyramid(num)

if __name__ == "__main__":
    main()
