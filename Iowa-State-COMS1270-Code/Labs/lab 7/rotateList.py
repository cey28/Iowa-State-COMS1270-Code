# Ceyliin Telli        2025-07-17
# Lab #7 - rotateList.py
# This program takes a list of integers and a rotation value,
# then rotates the list left or right based on the value.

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

def rotateList(lst, rot):
    n = len(lst)
    if n == 0:
        return lst
    rot = rot % n  
    if rot == 0:
        return lst
    elif rot > 0:
        return lst[-rot:] + lst[:-rot]
    else:
        rot = abs(rot)
        return lst[rot:] + lst[:rot]

def main():
    int_list = get_input_list()
    try:
        rot = int(input("Enter rotation amount (positive for right, negative for left): "))
    except ValueError:
        print("Invalid number. Exiting.")
        return
    rotated = rotateList(int_list, rot)
    print("Rotated list:", rotated)

if __name__ == "__main__":
    main()
