#!/usr/bin/env python
# coding: utf-8

# TASK 5 – STUDENT INFORMATION MANAGEMENT SYSTEM

# In[1]:


name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

mark1 = float(input("Enter marks in Subject 1: "))
mark2 = float(input("Enter marks in Subject 2: "))
mark3 = float(input("Enter marks in Subject 3: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\nSTUDENT REPORT")
print("----------------------")
print("Name:", name)
print("Roll Number:", roll_no)
print("Subject 1:", mark1)
print("Subject 2:", mark2)
print("Subject 3:", mark3)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))

if average >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")


# In[ ]:




