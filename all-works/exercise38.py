# Exercise 38: Scrape names and prices into a report
# Day 14 - Enoch's Python journey

html_text = '<div class="shop"><h2>Laptop</h2><span>$899</span><h2>Mouse</h2><span>$25</span><h2>Keyboard</h2><span>$45</span></div>'
total = 0 
start = 0
while True:
    name_start = html_text.find('<h2>', start)
    if name_start == -1:
        break
    name_end = html_text.find('</h2>', name_start)
    name = html_text[name_start + 4:name_end]
    pos = html_text.find('$', name_end)
    end = html_text.find('<', pos)
    price = int(html_text[pos + 1:end])
    print(f"{name}: ${price:.2f}")
    total += price
    start = pos + 1
print(f"Total: ${total:.2f}")
