# Assignment 3 - Question 38
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [1, 2, 2, 3, 4, 3, 5]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print("List without duplicates =", unique)
