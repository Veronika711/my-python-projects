# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), შეყვანილი მონაცემების 
# საფუძველზე გამოითვლის BMI-ს(Body Mass Index). ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight


mass = float(input("weight (kg): "))
heig = float(input("height (m): "))

BMI = round(mass / heig**2, 2)

print(f"BMI (Body Mass Index) = {BMI}")

if BMI < 19: 
    print("You are underweight")
if 19 <= BMI <= 25: 
    print("You are normalweight") 
if BMI > 25: 
    print("You are overweight")

print("\n")        

# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს 
# და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.

num1 = float(input("number 1: "))
num2 = float(input("number 2: "))
oper = input("arithmetic operator: ")

if oper == "/" and num2 == 0: 
    print("ERROR: Cannot divide by zero!")
else:
    result = eval(f"{num1} {oper} {num2}")
    print(f"result: {result} = {num1} {oper} {num2}")

print("\n")      


# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, 
# ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. 
# თუ რიცხვები განსხვავებულია,იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!

num1 = int(input("number 1: "))
num2 = int(input("number 2: "))
num3 = int(input("number 3: "))

if num1 == num2 or num1 == num3 or num2 == num3:
    print("შეიყვანე განსხვავებული რიცხვები!")
else:
    if num1 > num2 and num1 > num3:
        print(f"ყველაზე დიდი რიცხვია number 1:  {num1}")
    elif num2 > num1 and num2 > num3:
        print(f"ყველაზე დიდი რიცხვია number 2:  {num2}")
    else:
        print(f"ყველაზე დიდი რიცხვია number 3:  {num3}")

print("\n")        

