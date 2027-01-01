# Exercise 44: Filter expensive products with the API
# Day 20 - Enoch's Python journey

products = [{"name": "Laptop", "price": 899}, {"name": "Mouse", "price": 25}, {"name": "Keyboard", "price": 45}, {"name": "Headphones", "price": 79}]

def get_expensive_products(min_price):
    result = []
    for product in products:
        if product["price"] >= min_price:
            result.append(product)
    return result

print(get_expensive_products(40))
print(len(get_expensive_products(40)))
