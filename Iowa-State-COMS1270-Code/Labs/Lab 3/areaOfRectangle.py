# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the area of a rectangle using a function and user input.

# CITATION - URL: https://www.mathsisfun.com/geometry/area.html
# CITATION - Author: Math is Fun
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def areaOfRectangle(base, height):
    # CITATION - URL: https://www.mathsisfun.com/geometry/area.html
    # CITATION - Author: Math is Fun
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return base * height

def main():
    base = float(input("Enter the base (length) of the rectangle: "))
    height = float(input("Enter the height of the rectangle: "))
    area = areaOfRectangle(base, height)
    print("The area of the rectangle with base", base, "and height", height, "is", area)

if __name__ == "__main__":
    main()
