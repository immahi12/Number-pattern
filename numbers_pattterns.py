# number_patterns.py
# Name: [Your Name]
# Date: [Today's Date]
# Description: Program to print simple number patterns using loops.

def pattern_1(n):
    """Prints a right-angled triangle pattern"""
    for i in range(1, n + 1):
        print(*range(1, i + 1))

def pattern_2(n):
    """Prints a reverse right-angled triangle pattern"""
    for i in range(n, 0, -1):
        print(*range(1, i + 1))

# Input validation
try:
    num = int(input("Enter a number for pattern size: "))
    if num <= 0:
        print("Please enter a positive number!")
    else:
        print("\nPattern 1:")
        pattern_1(num)
        print("\nPattern 2:")
        pattern_2(num)
except ValueError:
    print("Invalid input! Please enter a valid number.")