# Assignment 3 - Question 07
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ")
digits = alphabets = special = 0
for ch in text:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        alphabets += 1
    else:
        special += 1
print("Digits =", digits)
print("Alphabets =", alphabets)
print("Special characters =", special)
