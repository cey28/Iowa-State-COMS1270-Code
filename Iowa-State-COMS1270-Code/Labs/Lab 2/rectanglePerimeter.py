# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the perimeter of a rectangle using a function and user input.

# CITATION - URL: https://www.mathsisfun.com/geometry/perimeter.html
# CITATION - Author: Math is Fun
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def rectanglePerimeter(length, width):
    # CITATION - URL: https://www.mathsisfun.com/geometry/perimeter.html
    # CITATION - Author: Math is Fun
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return 2 * (length + width)

def main():
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    perimeter = rectanglePerimeter(length, width)
    print("The perimeter of the rectangle with length",
          length, "and width", width, "is", perimeter)

if __name__ == "__main__":
    main()
