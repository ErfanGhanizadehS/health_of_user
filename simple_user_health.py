name = input("Please enter your name: ")
family = input("Please enter your family: ")
id_number = input("Please enter your id number: ")
age = int(input("Please enter your age: "))
height = float(input("Please enter your height (cm): "))
weight = float(input("Please enter your weight (kg): "))
height_in_meters = height / 100
bmi = weight / (height_in_meters ** 2)

if bmi < 18.5:
    result = "Underweight"
elif 18.5 <= bmi < 24.9:
    result = "Normal weight"
elif 24.9 <= bmi < 29.9:
    result = "Overweight"
else:
    result = "Obesity"

print("="*50)
print(f"Hello {name} {family}!")
print(f"Your ID number is: {id_number}")
print(f"Your age is: {age}")
print(f"Your height: {height} cm")
print(f"Your weight: {weight} kg")
print(f"Your BMI is: {bmi}")
print("*"*50)
print(f"Category: {result}")
print("="*50)
