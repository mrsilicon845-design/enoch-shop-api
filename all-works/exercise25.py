# Exercise 25: Try and except homework
# Day 8 - Enoch's Python journey
# Sample answers for input(): Alex, 25, 12.50

try:
    name = input("What is your name? ")
    age = int(input("How old are you? "))
    price = float(input("Price in dollars? "))
    person = {"name": name, "age": age, "price": price}
    print(person)
    print(f"Hello {name}, you are {age}")
    total = price * 2
    print(f"Total: ${total:.2f}")
except ValueError:
    print("Please type a number")    
