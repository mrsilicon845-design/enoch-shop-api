# Exercise 46: Project 3 Report Maker, turn a messy CSV into a clean report
# Day 22 - Enoch's Python journey

csv_text = "Name,Price\n laptop ,899\nMOUSE,25\nkeyboard ,45\n"
lines = csv_text.splitlines()
total = 0
for line in lines[1:]:
    parts = line.split(",")
    name = parts[0].strip().title()
    price = int(parts[1])
    print(f"{name}: ${price:.2f}")
    total += price
print(f"Total: ${total:.2f}")
