# Day 1 — Printing, variables, and input

Goal for today: write a small program that asks questions and prints answers back.

## 1. print() shows things on the screen

```python
print("Hello, EZI!")
print("I am learning Python")
```

Text must be inside quotes. A line starting with `#` is a comment — Python ignores it.

```python
# This is a comment for humans
print("Python ignores the line above")
```

## 2. Variables store information

A variable is a named box. `=` puts a value into the box.

```python
name = "EZI"
age = 18
height = 1.75
is_learning = True

print(name)
print(age)
```

Data types:
- `"EZI"` — string (text, in quotes)
- `18` — integer (whole number)
- `1.75` — float (decimal number)
- `True` / `False` — boolean

Variable names: use lowercase words with underscores, like `dream_job`.
No spaces, and don't start with a number.

You can change a variable's value:

```python
score = 10
score = 25
print(score)   # prints 25, the newest value
```

## 3. f-strings put variables inside text

Put `f` before the quotes and variables inside `{ }`.

```python
name = "EZI"
age = 18
print(f"My name is {name} and I am {age} years old.")
```

## 4. input() asks the user

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

Important: `input()` always gives you text (a string), even if the user types a number.
To do maths with it, convert it with `int()` (whole number) or `float()` (decimal).

```python
age = int(input("How old are you? "))
print(f"In 5 years you will be {age + 5}.")
```

## Exercises

### Exercise 1 — About me
Create variables for your name, age, city, and favourite food.
Print one sentence using an f-string, like:
`I am EZI, I am 18, I live in Lagos, and I love rice.`
(Use your real details.)

### Exercise 2 — Profile program
Ask the user for their name, age, and dream job with `input()`.
Print:
```text
Hello EZI. You are 18 years old.
Your dream job is Python developer.
In 10 years, you will be 28.
```

### Exercise 3 — Predict the output
Without running it, what does this print? Why?

```python
x = 5
x = x + 3
print(x)
```

## Common beginner errors
- Forgetting quotes around text: `print(Hello)` → error. Use `print("Hello")`.
- Forgetting a closing bracket or quote.
- Doing maths with input text: `"18" + 5` → error. Convert with `int()` first.
- Capital letters matter: `Name` and `name` are different variables.
