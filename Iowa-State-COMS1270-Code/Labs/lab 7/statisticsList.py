# Ceyliin Telli        2025-07-17
# Lab #7 - statisticsList.py
# This program generates a random list of integers, finds the mean and median of the list,
# and prints the results without using built-in sum() or statistics modules.

import random

def generateInput():
    length = random.randint(200, 500)
    rand_list = []
    for _ in range(length):
        rand_list.append(random.randint(1, 2000))
    return rand_list

def findMean(lst):
    
    total = 0
    for num in lst:
        total += num
    return total / len(lst)

def findMedian(lst):
    
    lst.sort()
    n = len(lst)
    mid = n // 2
    if n % 2 == 1:
        return lst[mid]
    else:
        return (lst[mid - 1] + lst[mid]) / 2

def main():
    rand_list = generateInput()
    mean = findMean(rand_list)
    median = findMedian(rand_list)
    print("Mean: {0:.2f} Median: {1:.2f}".format(mean, median))

if __name__ == "__main__":
    main()
