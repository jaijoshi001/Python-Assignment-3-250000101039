# Assignment 3 - Question 43
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 20, 30, 40, 50]
value = int(input("Enter element to find: "))
if value in numbers:
    print("Index =", numbers.index(value))
else:
    print("Element not found.")
