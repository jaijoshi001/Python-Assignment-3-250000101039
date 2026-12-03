# Assignment 3 - Question 13
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ")
ch = input("Enter a character: ")
if text.startswith(ch) and text.endswith(ch):
    print("String starts and ends with", ch)
else:
    print("Condition is not satisfied")
