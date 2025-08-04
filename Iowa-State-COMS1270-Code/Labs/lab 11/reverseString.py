# Ceylin Telli               8-4-2025
# Lab #11 - COM S 1270
# This program reverses a string using both iterative and recursive methods.

def reverseIterative(s):
    """Reverse a string using iteration (no slicing allowed)"""
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

def reverseRecursive(s):
    """Reverse a string using recursion (no loops allowed)"""
    if len(s) <= 1:
        return s
    return reverseRecursive(s[1:]) + s[0]

def main():
    text = input("Enter a string: ")

    result_iter = reverseIterative(text)
    print("Iterative:", result_iter)

    result_rec = reverseRecursive(text)
    print("Recursive:", result_rec)

if __name__ == "__main__":
    main()

