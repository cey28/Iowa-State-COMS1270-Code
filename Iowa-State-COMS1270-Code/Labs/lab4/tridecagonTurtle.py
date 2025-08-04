# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code draws a regular tridecagon (13-sided polygon) using turtle graphics.

# CITATION - URL: https://mathvox.com/geometry/polygons/regular-polygons/angles-of-a-regular-polygon/
# CITATION - Author: Mathvox
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

import turtle

def tridecagonTurtle(s, x, y, t):
    t.penup()
    t.goto(x, y)
    t.pendown()
    for _ in range(13):
        t.forward(s)
        t.left(360 / 13)  # ≈ 27.69 degrees

def main():
    s = int(input("Enter the length of one side: "))
    x = int(input("Enter the starting x-coordinate: "))
    y = int(input("Enter the starting y-coordinate: "))

    t = turtle.Turtle()
    tridecagonTurtle(s, x, y, t)
    turtle.done()

if __name__ == "__main__":
    main()
