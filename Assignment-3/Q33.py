# Assignment 3 - Question 33
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 20, 30, 20, 40]
value = int(input("Enter element to remove: "))
if value in numbers:
    numbers.remove(value)
print(numbers)
