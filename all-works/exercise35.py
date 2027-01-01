# Exercise 35: Find a price in web page text
# Day 13 - Enoch's Python journey

html_text = '<div class="product"><h2>Laptop</h2><span class="price">$899</span></div>'
price_start = html_text.find('$')
price = html_text[price_start: price_start + 4]
print(price)
print(len(html_text))
