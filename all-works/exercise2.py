# Day 1, Exercise 2: Profile program
#
# Ask the user for:
#   1. their name
#   2. their age (remember int() for maths)
#   3. their dream job
#
# Then print:
#   Hello enoch. You are 17 years old.
#   Your dream job is Python developer.
#   In 10 years, you will be 27.
#
# Write your code below this line.
name=input("what's your name?")
age=int(input("how old are you?"))
dream_job=input("what's your dream job? ")
print(f"hello {name}.I am {age} years old")
print(f"my dream job is {dream_job}")
print(f"In 10 years, I will be {age+10}")