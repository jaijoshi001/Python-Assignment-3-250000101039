# Assignment 3 - Question 05
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ")
reverse = text[::-1]
if text == reverse:
    print("Palindrome")
else:
    print("Not a palindrome")
