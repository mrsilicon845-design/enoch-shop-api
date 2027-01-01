# Free practice - client-style gift-shop CSV (not a numbered exercise)
# Expected total: $113.00

csv_text = "Product,Price\n desk lamp ,34\nNOTEBOOK,12\nbackpack,49\n water bottle ,18"
lines = csv_text.splitlines()
total = 0
for line in lines[1:]:
    parts = line.split(",")
    names = parts[0].strip().title()
    price = int(parts[1])
    total += price
    print(f"{names}: ${price:.2f}")    
print(f"Total: ${total:.2f}")    
