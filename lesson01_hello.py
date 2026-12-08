# Lesson 1: your first Python program
#
# Any line that starts with "#" is a comment. Python ignores it.
# Comments are notes for humans reading the code.
#
# To run this file, type in a terminal:
#     python3 lesson01_hello.py


# 1. Printing: show text on the screen.
print("Hello, world!")


# 2. Variables: a name that holds a value, like a labelled box.
name = "Sam"
age = 30

print("My name is", name)
print("Next year I will be", age + 1)


# 3. Types of values.
#    "text in quotes" is a string (str)
#    30 is a whole number (int)
#    1.75 is a decimal number (float)
#    True / False is a yes/no value (bool)
height = 1.75
likes_python = True

print(type(name), type(age), type(height), type(likes_python))


# 4. f-strings: put variables straight inside text.
#    Note the "f" before the quotes and the {curly braces}.
print(f"{name} is {age} years old and {height} m tall.")


# ---------------------------------------------------------------
# YOUR TURN
# a) Change name and age above to your own, then run the file again.
# b) Make a variable called city and print: "I live in <city>."
#    using an f-string.
# ---------------------------------------------------------------
