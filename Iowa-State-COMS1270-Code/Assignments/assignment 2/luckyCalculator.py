# Lucky Calculator!
# Ceylin Telli          6-30-2025
# Assignment #2 
#
# This calculator allows the user to perform 7 basic math operations,
# or generate a random 'lucky number' between two values.

import random


print("Lucky Calculator!\n")
print("By: Your Name Here")
print("[COM S 1270]\n")

choice = input("What would you like to do?\n\n[c]alculator, [l]ucky number, [q]uit: ").lower()

if choice == 'c':
    op = input("\nPlease Choose a Calculation [+], [-], [*], [/], [//], [%], [**]: ")
    if op in ['+', '-', '*', '/', '//', '%', '**']:
        a = int(input("Please Enter An Integer: "))
        b = int(input("Please Enter An Integer: "))

        if op in ['/', '//', '%'] and b == 0:
            print(f"ERROR in {op} Function: b = 0")
            b = 1  
        if op == '+':
            result = a + b
        elif op == '-':
            result = a - b
        elif op == '*':
            result = a * b
        elif op == '/':
            result = a / b
        elif op == '//':
            result = a // b
        elif op == '%':
            result = a % b
        elif op == '**':
            result = a ** b

        print("The result of your calculation was:", result)

    else:
        print('ERROR: You must enter either "+", "-", "*", "/", "//", "%", or "**"')

elif choice == 'l':
    a = int(input("Please Enter An Integer: "))
    b = int(input("Please Enter An Integer: "))
    lucky = random.randint(a, b)
    print("Your lucky number is:", lucky)

elif choice == 'q':
    print("Goodbye!")

else:
    print("ERROR: I did not understand your input... Please try again...")
