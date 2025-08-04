# Ceylin Telli                          6-29-2025
# Lab Week 3 - This code calculates the distance traveled using speed and time.

# CITATION - URL: https://www.cuemath.com/measurement/formula-for-distance/
# CITATION - Author: Cuemath
# CITATION - Date Written/Posted: Unknown
# CITATION - Date Accessed: 6-29-2025

def distanceSpeedTime(speed, time):
    # CITATION - URL: https://www.cuemath.com/measurement/formula-for-distance/
    # CITATION - Author: Cuemath
    # CITATION - Date Written/Posted: Unknown
    # CITATION - Date Accessed: 6-29-2025
    return speed * time

def main():
    speed = float(input("Enter the speed in meters per second: "))
    time = float(input("Enter the time in seconds: "))
    distance = distanceSpeedTime(speed, time)
    print("The distance traveled at", speed, "m/s for",
          time, "seconds is", distance, "meters")

if __name__ == "__main__":
    main()
