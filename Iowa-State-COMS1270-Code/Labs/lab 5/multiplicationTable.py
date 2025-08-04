# Ceylin Telli                      July 10, 2025
# Lab #5 - multiplicationTable.py
# This program prints a multiplication table from lowNum to highNum using nested loops.

def multiplicationTable(lowNum, highNum):
    for i in range(lowNum, highNum + 1):
        for j in range(lowNum, highNum + 1):
            print(str(i * j).rjust(4), end="")
        print()

def main():
    lowNum = int(input("Enter the starting number: "))
    highNum = int(input("Enter the ending number: "))

    multiplicationTable(lowNum, highNum)

if __name__ == "__main__":
    main()
