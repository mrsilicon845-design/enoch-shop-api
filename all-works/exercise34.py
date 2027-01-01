# Exercise 34: Clean names and make a report
# Day 12 - Enoch's Python journey

products = [{"name": " laptop ", "price": 899},
            {"name": "MOUSE", "price": 25},
            {"name": "keyboard ", "price": 45}]
total = 0
for product in products:
    name = product["name"].strip().title()
    print(f"{name}: ${product['price']:.2f}")  
    total += product["price"]
print(f"Total: ${total:.2f}")              
