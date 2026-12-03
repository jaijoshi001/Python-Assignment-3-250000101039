# Assignment 3 - Question 04
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ")
reverse = ""
for ch in text:
    reverse = ch + reverse
print("Reversed string =", reverse)
