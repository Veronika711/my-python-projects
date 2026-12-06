# 1. მოცემულია პროდუქტების ლისტი:
# ა. დაბეჭდეთ ყველა პროდუქტის დასახელება
# ბ. გამოითვალეთ ყველა პროდუქტის ღირებულების ჯამი(ანუ პროდუქტის ფასი უნდა გაამრავლოთ რაოდენობაზე და დააჯამოთ)

products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]

for prod in products:
    for name in prod:
        print(name)

print(".....................................................1.a.")

total = 0

for prod in products:
    for name in prod:
        price = prod[name]["price"]
        quantity = prod[name]["quantity"]

        total += price * quantity

print("Total price:", total)      
  
print(".....................................................1.b.")


# 2. დაწერეთ ფუნქცია, რომელიც პარამეტრად მიიღებს მომხმარებლის მიერ შეყვანილ ტექსტს 
# და ამ ტექსტში დათვლის რამდენი სიმბოლო იყო მაღალ რეგისტრში შეყვანილი 
# და ასევე ამ ტექსტს გადააქცევს uppercase-ად ანუ მაღალ რეგისტრში დააბრუნებს, 
# მაგალითად, მომხმარებელმა თუ შეიყვანა ტექსტი Hello woRld, ფუნქციამ უნდა დააბრუნოს რომ 
# 2 დიდი ასოა ამ ტექსტში და ეს ტექსტი აქციოს HELLO WORLD-ად.

def count_upper(text):
    count = 0

    for i in text:
        if i.isupper():
            count += 1
         
    print("Count upper letters: ", count)

    return text.upper()

inp_text = input("Enter text: ")

result = count_upper(inp_text)

print("Uppercase: ", result)

print(".....................................................2.")

# 3. დაწერეთ ფუნქცია, რომელიც პარამეტრად მიიღებს ე.წ. camel case ცვლადებს და დააბრუნებს snake case სახით, 
# ანუ თუ გადავცემთ ცვლადს firstName დააბრუნებს first_name, name დააბრუნებს ისევ name, 
# preferredFirstName დააბრუნებს preferred_first_name, lastName დააბრუნებს last_name და ასე შემდეგ.

def camel_to_snake(text):
    result = ""

    for i in text:
        if i.isupper():
            result += "_" + i.lower()
        else:
            result += i

    return result

inp_text = input("Enter text: ")

result = camel_to_snake(inp_text)

print("camelCase to snake_case: ", result)

print(".....................................................3.")
