# Exercise 43: Add a product to the API
# Day 19 - Enoch's Python journey

products = [{"name": "Laptop", "price": 899}, {"name": "Mouse", "price": 25}, {"name": "Keyboard", "price": 45}]

def get_all_products():
    return products

def get_product(name):
    for product in products:
        if product["name"] == name:
            return product
    return None

def add_product(name, price):
    products.append({"name": name, "price": price})
    return products

print(get_all_products())
add_product("Headphones", 79)
print(get_all_products())
print(get_product("Headphones"))
