# Exercise 29: Read a real CSV text
# Day 10 - Enoch's Python journey

csv_text = "Name,Age,City\nAlex,25,New York\nEmma,30,Chicago\nLiam,22,Los Angeles"
lines = csv_text.splitlines()
print(lines[0])
print(len(lines))
for line in lines[1:]:
    parts = line.split(",")
    print(parts[0])
    print(parts[1])
