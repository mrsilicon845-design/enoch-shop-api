# Exercise 42: My first API
# Day 18 - Enoch's Python journey

products = [{"name": "Laptop", "price": 899}, {"name": "Mouse", "price": 25}, {"name": "Keyboard", "price": 45}]
def get_all_products():
    return products
def get_product(name):
    for product in products:
        if product["name"] == name:
            return product
    return None 
print(get_all_products())
print(get_product("Laptop"))
print(get_product("Mouse"))                
