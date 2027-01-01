# Exercise 33: Make a price report
# Day 12 - Enoch's Python journey

products = [{"name": "Laptop", "price": 899},
             {"name": "Mouse", "price": 25},
             {"name": "Keyboard", "price": 45}]
total = 0
for product in products:
    print(f"{product['name']}: ${product['price']:.2f}")
    total += product["price"]
print(f"Total: ${total:.2f}")    
