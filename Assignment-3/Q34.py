# Assignment 3 - Question 34
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 20, 30, 40, 50]
position = int(input("Enter index to delete: "))
if position >= 0 and position < len(numbers):
    removed = numbers.pop(position)
    print("Removed:", removed)
print(numbers)
