# 1. დაწერეთ ფუნქცია, რომელიც პარამეტრად მიიღებს რიცხვს, თუ რამდენჯერ უნდა ჰკითხოს მომხმარებელს რიცხვი 
#    და საბოლოოდ დააჯამებს ყველა შეყვანილ რიცხვს, თუ არგუმენტად არ გადაეცა არანაირი რიცხვი, 
#    მაშინ ფუნქციამ 5-ჯერ ჰკითხოს მომხმარებელს რიცხვის შეყვანა და დააჯამოს ეს 5 რიცხვი. დააბრუნეთ საბოლოო ჯამი

print("#1 ---------------------------------------------------------------")

def sum_numbers(n=5):
    total_sum = 0

    for i in range(n):
        num = int(input("Enter number: "))
        total_sum += num

    return total_sum

print(sum_numbers())

# 2. დაწერეთ ფუნქცია რომელიც მიიღებს არგუმენტების განუსაზღვრელ რაოდენობას მთელი რიცხვების სახით და დააბრუნებს
#    ორ ლისტს, ერთ ლისტში იქნება გადაცმული არგუმენტებიდან კენტი რიცხვები ხოლო მეორე ლისტში ლუწი რიცხვები

print("#2 ---------------------------------------------------------------")

def odd_even(*args):
    odd_list = []
    even_list = []

    for i in args:
        if i % 2 == 0:
            even_list.append(i)
        else: 
            odd_list.append(i)

    return odd_list, even_list
     
odd_list, even_list = odd_even(1, 29, 37, 4, 5, 45, 36)

print("Odd numbers:", odd_list)
print("Even numbers:", even_list)



# 3. დაწერეთ ფუნქცია, რომელსაც პარამეტრად გადაეცემა მომხმარებლის მიერ შეყვანილი წინადადება და ამ წინადადებაში 
#   დაითვლის სიტყვებს და დიქტის სახით დააბრუნებს თუ რომელი სიტყვა რამდენჯერ არის, 
#   მაგ: "This is a test. This test is fun." --> დააბრუნებს დიქტის შემდეგი სახით: 
#   {'this': 2, 'is': 2, 'a': 1, 'test': 2, 'fun': 1} უნდა იყოს case insensitive 
#   (ანუ დიდ და პატარა ასოებს არ უნდა ჰქონდეს მნიშვნელობა!)

print("#3 ---------------------------------------------------------------")
import string

def count_words(sentence):
    
    words = sentence.lower().split()
    words = [w.strip(string.punctuation) for w in words]

    result = {}

    for i in words:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    return result       

sentence = input("Enter a sentence: ")
print(count_words(sentence))


# 4. მოცემულია პროდუქტების ლისტი:

#    products = [
#     {"name": "Laptop", "price": 1200},
#     {"name": "Mouse", "price": 15},
#     {"name": "Keyboard", "price": 25},
#     {"name": "Monitor", "price": 150},
#     {"name": "Power", "price": 100},
#     {"name": "Pad", "price": 10},
# ]

# filter() ფუნქციის გამოყენებით გაფილტრეთ და გამოიტანეთ პროდუქტები, რომლის ფასი ნაკლებია 100-ზე;
# map() ფუნქციის გამოყენებით გამოიტანეთ ყველა პროდუქტის სახელი და ფასი
# sorted() ფუნქციის გამოყენებით დაასორტირეთ პროდუქტების სია ფასის მიხედვით
# reduce() ფუნქციის გამოყენებით გამოიტანეთ ყველა პროდუქტის ფასების ჯამი

print("#4 ---------------------------------------------------------------")

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]

filtered_products = list(filter(lambda x: x["price"] < 100, products))
map_products = list(map(lambda x : (x["name"], x["price"]), products))
sorted_products = sorted(products, key=lambda x: x["price"])

from functools import reduce
reduce_products = reduce(lambda x, y: x + y["price"], products, 0)

print("filtered products: ", filtered_products, "\n")
print("map products: ", map_products, "\n")
print("sorted products: ", sorted_products, "\n")
print("reduce products: ", reduce_products, "\n")



# 5. დაწერეთ რეკურსიული ფუნქცია, რომელსაც პარამეტრად გადაეცემა რიცხვი და დააბრუნებს 1-დან ამ რიცხვის ჩათვლით 
#    ყველა რიცხვის ჯამს

print("#5 ---------------------------------------------------------------")

def sum_num(n):
    if n == 1: 
        return 1
    return n + sum_num(n-1)

num = int(input("Enter Number: "))

print("Result:      ", sum_num(num))
