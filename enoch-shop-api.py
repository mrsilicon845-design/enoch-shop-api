# Enoch's Shop API — Project 1 + Exercise 42
# Built from Exercise 41 (Data Cleaner) and Exercise 42 (My first API).
# It cleans messy product names, makes a tidy report,
# and lets a website ask for the products through two functions.

products = [{"name": "Laptop", "price": 899}, {"name": "Mouse", "price": 25}, {"name": "Keyboard", "price": 45}]
messy_products = [{"name": " laptop ", "price": 899}, {"name": "MOUSE", "price": 25}, {"name": "keyboard", "price": 45}]


def clean_name(name):
    return name.strip().title()


def report_line(name, price):
    return f"{name}: ${price:.2f}"


def get_all_products():
    return products


def get_product(name):
    for product in products:
        if product["name"] == name:
            return product
    return None


total = 0
for product in messy_products:
    name = clean_name(product["name"])
    print(report_line(name, product["price"]))
    total += product["price"]
print(f"Total: ${total:.2f}")

print(get_all_products())
print(get_product("Laptop"))
print(get_product("Mouse"))
