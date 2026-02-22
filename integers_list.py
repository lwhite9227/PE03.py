# Program to find duplicate elements in a list of integers

# Create a list of integers with duplicate elements
integers = [10, 20, 30, 20, 20, 30, 40, 50, -20, 60, 60, -20, -20]

print("Input list:")
print(integers)

# Method 1: Using a set to track duplicates
duplicates = []
seen = set()

for num in integers:
    if num in seen and num not in duplicates:
        duplicates.append(num)
    seen.add(num)

print("\nDuplicate elements (Method 1 - using set):")
print(duplicates)

# Method 2: Using count() method
duplicates_method2 = []
for num in integers:
    if integers.count(num) > 1 and num not in duplicates_method2:
        duplicates_method2.append(num)

print("\nDuplicate elements (Method 2 - using count()):")
print(duplicates_method2)

# Method 3: Using dictionary to count occurrences
from collections import Counter

duplicates_method3 = [num for num, count in Counter(integers).items() if count > 1]

print("\nDuplicate elements (Method 3 - using Counter):")
print(duplicates_method3)
