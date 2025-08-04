# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the area of a circle using a function and user input.

# CITATION - URL: https://www.mathsisfun.com/geometry/circle-area.html
# CITATION - Author: Math is Fun
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

import math

def areaOfCircle(radius):
    # CITATION - URL: https://www.mathsisfun.com/geometry/circle-area.html
    # CITATION - Author: Math is Fun
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return math.pi * (radius ** 2)

def main():
    radius = float(input("Enter the radius of the circle: "))
    area = areaOfCircle(radius)
    print("The area of the circle with radius", radius, "is", area)

if __name__ == "__main__":
    main()
