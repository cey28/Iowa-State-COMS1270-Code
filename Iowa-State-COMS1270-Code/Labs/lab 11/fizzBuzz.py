# Ceylin Telli               8-4-2025
# Lab #11 - COM S 1270
# This program solves the FizzBuzz problem using two methods:
# 1. Modulus operator method
# 2. Dictionary-based method
# It also prints "Bazz" when a number is divisible by 7.

def fizzBuzzModulus(n):
    """Solves FizzBuzz using modulus operator"""
    result = []
    for i in range(1, n + 1):
        output = ""
        if i % 3 == 0:
            output += "Fizz"
        if i % 5 == 0:
            output += "Buzz"
        if i % 7 == 0:
            output += "Bazz"
        if output == "":
            output = str(i)
        result.append(output)
    return result

def fizzBuzzDict(n):
    """Solves FizzBuzz using dictionary approach"""
    result = []
    rules = {3: "Fizz", 5: "Buzz", 7: "Bazz"}

    for i in range(1, n + 1):
        output = ""
        for key in rules:
            if i % key == 0:
                output += rules[key]
        if output == "":
            output = str(i)
        result.append(output)
    return result

def main():
    try:
        n = int(input("Enter a positive integer: "))
        print("\nUsing modulus method:")
        print(fizzBuzzModulus(n))
        print("\nUsing dictionary method:")
        print(fizzBuzzDict(n))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()
