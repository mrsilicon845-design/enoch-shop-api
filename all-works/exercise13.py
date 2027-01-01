# Exercise 13: Quick test - All together again
# Day 5 - Enoch's Python journey
# Sample answers for input(): ama, 92, 12.00, 2, python123

name = input("whta i your name")
score = int(input("whta is your age?"))
price = float(input("whta is the price?"))
quantity = int(input("whta is the quantity?"))
password = input("password?")
print(name.upper())
print(len(name))
total = price * quantity
print(f"{total:.2f}")
if score >= 80 :
    print("Grade A")
elif score >= 60 :
    print("Grade B")
else :    
    print("Try again")
if password == "python123" :
    print("Welcome")
else:
    print("Wrong password")    
sum_total= 0
for number in range(1,5) :
    sum_total += number
print(sum_total)  
countdown =2
while countdown > 0 :
    print(countdown)
    countdown -= 1
print("Go!")                     
