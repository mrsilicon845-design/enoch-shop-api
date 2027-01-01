# Exercise 36: Find two prices in web page text
# Day 13 - Enoch's Python journey

html_text = '<div class="shop"><h2>Laptop</h2><span>$899</span><h2>Mouse</h2><span>$25</span></div>'
price1_start = html_text.find("$")
price1 = html_text[price1_start:price1_start + 4]
price2_start = html_text.find("$", price1_start +1)
price2 = html_text[price2_start:price2_start + 3]
print(price1)
print(price2)
