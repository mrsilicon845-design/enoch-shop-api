# Exercise 27: Add up a CSV column
# Day 9 - Enoch's Python journey

sales = [["Item", "Price"],   
         ["Laptop", 899],
         ["Mouse", 25],
         ["Keyboard", 45]]
total = 0
for row in sales[1:]:
    total += row[1]
    print(row)
print(total)
print(f"Total: ${total:.2f}")            
