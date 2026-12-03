# Assignment 3 - Question 02
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ").lower()
count = 0
for ch in text:
    if ch in "aeiou":
        count = count + 1
print("Number of vowels =", count)
