#Conditional statements
if (10 > 5):
    print("10 is greater than 5")

    age = 19
    if (age >= 18):
        print("You are an adult.")
    else:
         print("You are a child")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")

print(f"{num} is even" if (num % 2 == 0) else f"{num} is odd")

num = int(input("Enter a number: "))
print(f"{num} is positive" if (num > 0) else f"{num} is negative")

num = 5
if (num > 10):
    print(f"{num} is above 10")
    if num > 20:
        print(f"{num} is also above 20")
    else: 
        print(f"{num} is not above 20")
else: 
    print(f"{num} is not above 10")





#BMI Calculator

weight = float(input("Please enter your weight: "))
height = float(input("Please enter your height: "))

bmi = weight/(height ** 2)

print(f"Your BMI is: {bmi:.1f}")

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal Weight: Healthy"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print(f"Your BMI is {bmi:.1f} ({category})")