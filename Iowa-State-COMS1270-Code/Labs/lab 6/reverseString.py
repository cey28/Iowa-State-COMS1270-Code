# reverseString.py
# Name: Your Name
# Date: July 10, 2025
# Lab #6
# This program shows five different ways to reverse a string entered by the user.


def reverseStringV1(text):
    return text[::-1]


def reverseStringV2(text):
    return ''.join(reversed(text))


def reverseStringV3(text):
    reversed_text = ""
    for i in range(len(text) - 1, -1, -1):  
        reversed_text += text[i]
    return reversed_text


def reverseStringV4(text):
    reversed_text = ""
    for letter in text: 
        reversed_text = letter + reversed_text 
    return reversed_text


def reverseStringV5(text):
    reversed_text = ""
    index = len(text) - 1  
    while index >= 0:
        reversed_text += text[index]
        index -= 1
    return reversed_text


def main():
   
    user_text = input("Enter a string to reverse: ")

    
    print("V1 (slicing):", reverseStringV1(user_text))
    print("V2 (reversed function):", reverseStringV2(user_text))
    print("V3 (for loop + range):", reverseStringV3(user_text))
    print("V4 (for loop without range):", reverseStringV4(user_text))
    print("V5 (while loop):", reverseStringV5(user_text))


if __name__ == "__main__":
    main()
