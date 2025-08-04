# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the product of 'a' random integers in the range b to c (inclusive).

# CITATION - Inspired by [thinkcspy 5.7]

import random

def randomProduct(a, b, c):
    product = 1
    for _ in range(a):
        rand_num = random.randrange(b, c + 1)
        product *= rand_num
    return product

def main():
    a = int(input("Enter how many random numbers to multiply: "))
    b = int(input("Enter the start of the range: "))
    c = int(input("Enter the end of the range: "))

    answer = randomProduct(a, b, c)
    print("The answer is:", answer)

if __name__ == "__main__":
    main()
