# Exercise 4: Shop total
# Day 2 - Enoch's Python journey
# Sample answers for input(): beans, 20.50, 7

item = input("what's the item?")
price = float(input("what's the price?"))
quantity = int(input("what's the quantity"))
total = price*quantity
print(f"{item}*{quantity}={total:.2f}")
