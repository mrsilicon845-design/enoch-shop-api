# Day 2 — Numbers, maths, and working with text

Prepared after Day 1 (2026-12-22). Day 1 result: Exercise 1 — 95/100, Exercise 2 — 95/100.

Goal for today: build a small calculator-style program, then make text look neat.

## Warm-up (5 minutes, from memory)

Rewrite these two lines without looking at Day 1:

```python
name = input("What is your name? ")
age = int(input("How old are you? "))
```

Remember: quotes go around the question text, never around the `input` command.

## 1. Maths operators

```python
print(10 + 3)    # 13  add
print(10 - 3)    # 7   subtract
print(10 * 3)    # 30  multiply (star, not x)
print(10 / 3)    # 3.333... divide (always gives a decimal)
print(10 // 3)   # 3   whole-number division
print(10 % 3)    # 1   remainder
print(2 ** 3)    # 8   power: 2 x 2 x 2
```

Order matters, like maths class. Use brackets to be clear:

```python
print(2 + 3 * 4)     # 14
print((2 + 3) * 4)   # 20
```

Updating a box (you already met this on Day 1):

```python
score = 10
score = score + 5
print(score)   # 15
# Shorter way to write the same thing:
score += 5
print(score)   # 20
```

## 2. Numbers from the user

`input()` gives text. Convert before maths:

- `int(...)` for whole numbers: age, quantity
- `float(...)` for decimals: price, height

```python
price = float(input("Price of one item? "))
quantity = int(input("How many? "))
total = price * quantity
print(f"Total: {total}")
```

Rounding money to 2 decimal places inside an f-string:

```python
print(f"Total: {total:.2f}")
```

## 3. Working with text

```python
name = "enoch"
print(name.upper())      # ENOCH
print(name.capitalize()) # Enoch
print(len(name))         # 5  (number of characters)

city = "  dansoman  "
print(city.strip())      # removes spaces at both ends
```

Joining text with `+` works, but f-strings are clearer:

```python
print("Hello " + name)
print(f"Hello {name}")
```

Repeating text:

```python
print("-" * 20)
```

## Exercises

### Exercise 3 — Shop total (in `exercise3.py`)
Ask for an item name, its price (decimal), and how many the user wants.
Print the total rounded to 2 decimal places, like:

```text
3 x rice = 45.00
```

### Exercise 4 — Predict the output
Without running it, what does each line print? Why?

```python
print(7 % 2)
print(7 // 2)
print("ha" * 3)
x = 4
x *= 3
print(x)
```

## Style reminders from Day 1
- Spaces after commas and around `=`: `name = "enoch"`
- A space before a value in a sentence: `be {age + 10}`, not `be{age + 10}`
- Capital letter at the start of printed sentences
