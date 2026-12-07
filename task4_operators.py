#!/usr/bin/env python
# coding: utf-8

# TASK 4 – ARITHMETIC OPERATORS

# In[1]:


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nARITHMETIC CALCULATOR")
print("----------------------")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
    print("Modulus:", num1 % num2)
else:
    print("Division: Not possible")
    print("Modulus: Not possible")

print("Exponentiation:", num1 ** num2)


# In[ ]:




