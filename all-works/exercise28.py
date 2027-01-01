# Exercise 28: Clean messy CSV names
# Day 9 - Enoch's Python journey

names = ["  alex ", "EMMA", "liam", "  Sofia  "]
for name in names:
    print(name.strip().title())
print(len(names))
