# Ceylin Telli               8-4-2025
# Lab #11 - COM S 1270
# This program checks whether a string is a palindrome.
# It includes both iterative and recursive solutions.

def isPalindromeIterative(s):
    """Check if the string is a palindrome using iteration"""
    s = s.lower().replace(" ", "")  
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

def isPalindromeRecursive(s):
    """Check if the string is a palindrome using recursion"""
    s = s.lower().replace(" ", "")  
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return isPalindromeRecursive(s[1:-1])

def main():
    text = input("Enter a string: ")

    result_iter = isPalindromeIterative(text)
    print("Iterative result:", result_iter)

    result_rec = isPalindromeRecursive(text)
    print("Recursive result:", result_rec)

if __name__ == "__main__":
    main()
