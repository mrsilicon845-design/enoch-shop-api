# Exercise 43: Add a product to the API
# Day 19 - Enoch's Python journey
# NOT YET ATTEMPTED - starter only, no solution code yet.
# The task: add def add_product(name, price) using
# products.append({"name": name, "price": price}), then
# print(get_all_products()), add_product("Headphones", 79),
# print(get_all_products()), print(get_product("Headphones")).
# Replace this file with Enoch's own code once he attempts it.

products = [{"name": "Laptop", "price": 899}, {"name": "Mouse", "price": 25}, {"name": "Keyboard", "price": 45}]
def get_all_products():
    return products
def get_product(name):
    for product in products:
        if product["name"] == name:
            return product
    return None
