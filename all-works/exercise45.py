# Exercise 45: Project 2 Price Tracker, track a price change
# Day 21 - Enoch's Python journey

html_text = '<div class="shop"><h2>Laptop</h2><span>$899</span></div>'
old_price = 850
price_start = html_text.find('$')
price = int(html_text[price_start + 1:price_start + 4])
print(price)
if price > old_price:
    print(f"Price went up: ${price - old_price:.2f}")
print(f"Old: ${old_price:.2f}")
print(f"New: ${price:.2f}")
