# Exercise 41: Clean names with functions
# Day 17 - Enoch's Python journey

def clean_name(name):
    return name.strip().title()
def report_line(name, price):
    return f"{name}: ${price:.2f}"
products = [{"name": " laptop ", "price": 899}, {"name": "MOUSE", "price": 25}, {"name": "keyboard ", "price": 45}]        
total = 0
for product in products:
    name = clean_name(product["name"])
    print(report_line(name, product["price"]))
    total += product["price"]
print(f"Total: ${total:.2f}")    
