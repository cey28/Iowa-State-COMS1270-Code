# Ceylin Telli               8-4-2025
# Lab #11 - COM S 1270
# This program demonstrates multiple ways to solve the Two Sum problem.
# It includes naive and optimized methods, as well as functions to return all index pairs.

def twoSumLoops(nums, target):
    """Naive approach using nested loops to find the first pair of indices"""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

def twoSumDict(nums, target):
    """Optimized approach using a dictionary"""
    num_dict = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in num_dict:
            return [num_dict[diff], i]
        num_dict[num] = i
    return []

def twoSumLoopsAll(nums, target):
    """Finds all index pairs using nested loops"""
    result = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                result.append([i, j])
    return result

def twoSumDictAll(nums, target):
    """Finds all index pairs using dictionary (may return duplicates)"""
    result = []
    num_dict = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in num_dict:
            for idx in num_dict[diff]:
                result.append([idx, i])
        if num not in num_dict:
            num_dict[num] = []
        num_dict[num].append(i)
    return result

def main():
    nums = [2, 7, 11, 15, 2, 7]
    target = 9

    print("Input list:", nums)
    print("Target:", target)

    print("\nFirst pair using loops:", twoSumLoops(nums, target))
    print("First pair using dictionary:", twoSumDict(nums, target))
    print("All pairs using loops:", twoSumLoopsAll(nums, target))
    print("All pairs using dictionary:", twoSumDictAll(nums, target))

if __name__ == "__main__":
    main()
