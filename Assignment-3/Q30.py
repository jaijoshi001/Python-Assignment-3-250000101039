# Assignment 3 - Question 30
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even = odd = 0
for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even count =", even)
print("Odd count =", odd)
