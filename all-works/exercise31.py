# Exercise 31: API data with a list of dictionaries
# Day 11 - Enoch's Python journey

users = [{"name": "Alex", "age": 25, "city": "New York"},
         {"name": "Emma", "age": 30, "city": "Chicago"},
         {"name": "Liam", "age": 22, "city": "Los Angeles"}]
total = 0
for user in users:
    print(user["name"])
    print(user["age"])
    total += user["age"]
print(total)
print(f"Total age: {total}" )                 
