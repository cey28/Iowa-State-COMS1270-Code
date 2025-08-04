# Ceylin Telli                      July 10, 2025
# Lab #5 - numberDiamond.py
# This program prints a diamond-shaped pattern of numbers with a given number of rows.

def numberDiamond(num):

    for i in range(1, num + 1):
        spaces = " " * (num - i)
        numbers = ""
        for j in range(1, i + 1):
            numbers += str(j) + " "
        print(spaces + numbers.strip())

    for i in range(num - 1, 0, -1):
        spaces = " " * (num - i)
        numbers = ""
        for j in range(1, i + 1):
            numbers += str(j) + " "
        print(spaces + numbers.strip())

def main():
    num = int(input("Enter the number of rows for the diamond: "))
    numberDiamond(num)

if __name__ == "__main__":
    main()
