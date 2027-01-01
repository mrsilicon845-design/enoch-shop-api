# Exercise 30: Clean CSV text and add up the ages
# Day 10 - Enoch's Python journey

csv_text = "Name,Age,City\n  alex ,25,New York\nEMMA,30,Chicago\nliam,22,Los Angeles"
lines = csv_text.splitlines()
total = 0 
for line in lines[1:]:
    parts = line.split(",")
    name = parts[0].strip().title()
    age = int(parts[1])
    total += age 
    print(name)
    print(age)
print(total)
print(f"Total age: {total}")       
