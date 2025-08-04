# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the final velocity based on initial velocity, acceleration, and time.

# CITATION - URL: https://www.cuemath.com/physics/equations-of-motion/
# CITATION - Author: Cuemath
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def velocityAccelerationTime(initial_velocity, acceleration, time):
    # CITATION - URL: https://www.cuemath.com/physics/equations-of-motion/
    # CITATION - Author: Cuemath
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return initial_velocity + (acceleration * time)

def main():
    initial_velocity = float(input("Enter the initial velocity in meters per second: "))
    acceleration = float(input("Enter the acceleration in meters per second squared: "))
    time = float(input("Enter the time in seconds: "))

    final_velocity = velocityAccelerationTime(initial_velocity, acceleration, time)
    print("The final velocity with initial velocity", initial_velocity, "m/s, acceleration",
          acceleration, "m/s², and time", time, "seconds is", final_velocity, "m/s")

if __name__ == "__main__":
    main()
