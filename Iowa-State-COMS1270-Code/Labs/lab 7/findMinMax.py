# Ceyliin Telli        2025-07-17
# Lab #7 - findMinMax.py
# This program collects a list of integer strings from the user until '*' is entered,
# converts the list to integers, and finds the minimum and maximum without using built-in min/max functions.

def get_input_list():
    input_list = []
    while True:
        user_input = input("Enter an integer (* to stop): ")
        if user_input == "*":
            break
        input_list.append(user_input)
    return input_list

def findMin(lst):
    min_val = lst[0]
    for num in lst:
        if num < min_val:
            min_val = num
    return min_val

def findMax(lst):
    max_val = lst[0]
    for num in lst:
        if num > max_val:
            max_val = num
    return max_val

def main():
    str_list = get_input_list()
    numbers = [int(x) for x in str_list]
    
    minimum = findMin(numbers)
    maximum = findMax(numbers)
    
    print("Minimum value:", minimum)
    print("Maximum value:", maximum)

if __name__ == "__main__":
    main()
