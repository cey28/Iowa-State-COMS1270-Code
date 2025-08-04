# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the circumference of a circle using a function and user input.

# CITATION - URL: https://www.mathsisfun.com/geometry/circle-area.html
# CITATION - Author: Math is Fun
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

import math

def circleCircumference(radius):
    # CITATION - URL: https://www.mathsisfun.com/geometry/circle-area.html
    # CITATION - Author: Math is Fun
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return 2 * math.pi * radius

def main():
    radius = float(input("Enter the radius of the circle: "))
    circumference = circleCircumference(radius)
    print("The circumference of the circle with radius", radius, "is", circumference)

if __name__ == "__main__":
    main()
