# palindromeCheck.py
# Name: Your Name
# Date: July 10, 2025
# Lab #6
# This program checks if a string is a palindrome using two different methods.


from reverseString import reverseStringV1


def palindromeCheckV1(text):
    reversed_text = reverseStringV1(text)
    return text == reversed_text


def palindromeCheckV2(text):
    length = len(text)
    for i in range(length // 2):  
        if text[i] != text[length - 1 - i]:
            return False
    return True


def main():
    user_text = input("Enter a word to check for palindrome: ")

    
    is_palindrome_v1 = palindromeCheckV1(user_text)
    is_palindrome_v2 = palindromeCheckV2(user_text)

    
    print("V1 (using reverseString):", is_palindrome_v1)
    print("V2 (manual character check):", is_palindrome_v2)


if __name__ == "__main__":
    main()
