# Enoch's Shop API

A small Python project by Enoch, built in Week 3 of learning Python.

## What it does

- Cleans messy product names with `clean_name()` — it uses `.strip().title()`.
- Makes a tidy price report with `report_line()` — `Laptop: $899.00` and a total of `$969.00`.
- Answers like a simple API:
  - `get_all_products()` gives back all products.
  - `get_product("Laptop")` gives back just the Laptop.
  - `add_product("Headphones", 79)` adds a new product.
  - `get_expensive_products(40)` gives back only products costing $40 or more.

## Products

- Laptop — $899
- Mouse — $25
- Keyboard — $45
- Headphones — $79
- Total — $1048.00

## Portfolio projects (Week 3)

- Project 1 — Data Cleaner (Exercise 41): clean names with functions and make a price report.
- Project 2 — Price Tracker (Exercise 45): scrape today's $899 Laptop price and compare with yesterday's $850 — price went up $49.00.
- Project 3 — Report Maker (Exercise 46): turn a messy CSV into a clean report totalling $969.00.

All 46 exercises are in `all-works/` — `exercise01.py` to `exercise46.py`, plus `free-practice.py`, the client-style gift-shop practice totalling $113.00.

## How to run it

```bash
python3 enoch-shop-api.py
```

This is Project 1 (Data Cleaner) and Exercise 42 (My first API) put together, ready to show on GitHub and Upwork.
