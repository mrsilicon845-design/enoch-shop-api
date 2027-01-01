# Exercise 37: Scrape all prices and add them up
# Day 13 - Enoch's Python journey

html_text = '<div class="shop"><h2>Laptop</h2><span>$899</span><h2>Mouse</h2><span>$25</span><h2>Keyboard</h2><span>$45</span></div>'
total = 0 
start = 0
while True:
    pos = html_text.find("$", start)
    if pos == -1:
        break
    end = html_text.find('<',pos) 
    price_text = html_text[pos + 1:end]
    price = int(price_text)
    print(price)
    total += price 
    start = pos + 1
print(total)
print(f"Total: ${total:.2f}")    
