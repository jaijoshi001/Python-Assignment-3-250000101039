# Assignment 3 - Question 37
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 40, 20, 50, 30, 50]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
unique.sort()
if len(unique) >= 2:
    print("Second largest =", unique[-2])
else:
    print("Second largest element is not available.")
