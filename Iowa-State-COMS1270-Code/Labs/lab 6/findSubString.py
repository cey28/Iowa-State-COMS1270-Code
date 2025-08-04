# findSubString.py
# Name: Your Name
# Date: July 10, 2025
# Lab #6
# This program checks if a substring exists in a string using 3 different methods.


def findSubStringV1(text, sub):
    return text.find(sub)


def findSubStringV2(text, sub):
    if sub in text:  
        return text.index(sub)
    else:
        return -1


def findSubStringV3(text, sub):
    text_length = len(text)
    sub_length = len(sub)

    for i in range(text_length - sub_length + 1):
        
        if text[i:i+sub_length] == sub:
            return i
    return -1


def main():
    text = input("Enter a string: ")
    sub = input("Enter the substring to search for: ")

    result1 = findSubStringV1(text, sub)
    print("V1 (.find method):", result1)

    result2 = findSubStringV2(text, sub)
    print("V2 (.index with check):", result2)

    result3 = findSubStringV3(text, sub)
    print("V3 (manual check):", result3)


if __name__ == "__main__":
    main()
