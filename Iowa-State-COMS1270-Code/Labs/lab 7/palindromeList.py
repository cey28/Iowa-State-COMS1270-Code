# Ceyliin Telli        2025-07-17
# Lab #7 - palindromeList.py
# This program collects a list of strings from the user until '*' is entered,
# and checks if the list is a palindrome (same forwards and backwards).

def get_input_list():
    input_list = []
    while True:
        user_input = input("Enter a string (* to stop): ")
        if user_input == "*":
            break
        input_list.append(user_input)
    return input_list

def palindromeList(lst):
    for i in range(len(lst) // 2):
        if lst[i] != lst[-1 - i]:
            return False
    return True

def main():
    pal_list = get_input_list()
    is_palindrome = palindromeList(pal_list)
    print("The list is palindromic:", is_palindrome)

if __name__ == "__main__":
    main()
