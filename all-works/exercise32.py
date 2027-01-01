# Exercise 32: Filter API products
# Day 11 - Enoch's Python journey

products = [{"name": "Laptop", "price": 899},
             {"name": "Mouse", "price": 25},
             {"name": "Keyboard", "price": 45}]
total = 0
count = 0 
for product in products:
    if product["price"] >= 40:
        print(product["name"])
        print(product["price"])
        total += product["price"]
        count += 1
print(total)
print(count)
