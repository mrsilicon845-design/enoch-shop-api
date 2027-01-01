# Exercise 23: Try and except
# Day 8 - Enoch's Python journey
# Sample answers for input(): 25

try:
    age = int(input("How old are you?"))
    print(f"You are {age} years old")
except ValueError:
    print("Please type a number")    
