# Exercise 12: Homework - All together
# Day 4 - Enoch's Python journey
# Sample answers for input(): enoch, 75, 20.50, 3, python123

name = input("what is your name?")
score = int(input("what is your score?"))
price = float(input("what is the price?"))
quantity = int(input("what is the quantity?"))
password = input("password?")
print(name.upper())
print(len(name))
total = price * quantity
print(f"{total:.2f}")
if score >= 80:
    print("Grade A")
elif score >= 60:
    print("Grade B")
else:
    print("Try again")
if password == "python123":
    print("Welcome")
else:
    print("Wrong password")
sum_total = 0
for number in range(1, 4):
    sum_total += number
print(sum_total)
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1
print("Go!")
