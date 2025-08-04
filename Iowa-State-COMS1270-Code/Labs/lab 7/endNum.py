# Ceyliin Telli        2025-07-17
# Lab #7 - endNum.py
# This program takes a list of integers and a target number, and moves all occurrences of the
# target number to the end of the list while preserving the order of the other elements.

def get_input_list():
    input_list = []
    while True:
        user_input = input("Enter an integer (* to stop): ")
        if user_input == "*":
            break
        try:
            input_list.append(int(user_input))
        except ValueError:
            print("Please enter a valid integer.")
    return input_list

def endNum(lst, num):
    front = []
    back = []
    for item in lst:
        if item == num:
            back.append(item)
        else:
            front.append(item)
    return front + back

def main():
    int_list = get_input_list()
    try:
        num = int(input("Enter a number to move to the end: "))
    except ValueError:
        print("Invalid number. Exiting.")
        return
    result = endNum(int_list, num)
    print("Updated list:", result)

if __name__ == "__main__":
    main()
