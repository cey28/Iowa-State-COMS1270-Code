# tridecagonLSystem.py
# Name: Your Name
# Date: July 10, 2025
# Lab #6
# This program draws L-systems with turtle graphics and adds support for "H" (draw tridecagon)
# and "P" (move turtle to a random location)

import turtle
import random
from tridecagonTurtle import tridecagonTurtle


def applyRules(ch):
    if ch == 'F':
        return "F-F++F-FP"
    else:
        return ch


def processString(oldStr):
    newStr = ""
    for ch in oldStr:
        newStr += applyRules(ch)
    return newStr


def createLSystem(numIters, axiom):
    resultString = axiom
    for _ in range(numIters):
        resultString = processString(resultString)
    return resultString


def drawLSystem(t, instructions, angle, distance):
    for cmd in instructions:
        if cmd == 'F':
            t.forward(distance)
        elif cmd == '-':
            t.left(angle)
        elif cmd == '+':
            t.right(angle)
        elif cmd == 'H':
            tridecagonTurtle(t, distance)
        elif cmd == 'P':
            x = random.randint(-200, 200)
            y = random.randint(-200, 200)
            t.penup()
            t.goto(x, y)
            t.pendown()


def main():
    
    window = turtle.Screen()
    window.bgcolor("white")

    
    t = turtle.Turtle()
    t.speed(0)

    
    axiom = "FHF"
    numIterations = 2
    angle = 60
    step_length = 10

    
    instructions = createLSystem(numIterations, axiom)
    print("L-system instructions:", instructions)

    
    drawLSystem(t, instructions, angle, step_length)

    window.exitonclick()

if __name__ == "__main__":
    main()
