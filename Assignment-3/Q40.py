# Assignment 3 - Question 40
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
common = []
for num in list1:
    if num in list2 and num not in common:
        common.append(num)
print("Common elements =", common)
