# Exercise 24: Try and except with a price
# Day 8 - Enoch's Python journey
# Sample answers for input(): 12.50

try:
    price = float(input("Price in dollars? "))
    total = price * 2
    print(f"Total: ${total:.2f}")
except ValueError:
    print("Please type a number")
