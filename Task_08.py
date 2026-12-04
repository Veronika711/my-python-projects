# 1. დაწერეთ პროგრამა, რომელიც შექმნის დიქტს, რომელშიც key-ები იქნება 1-დან 10-ის ჩათვლით რიცხვები, 
# ხოლო value-ები key-ს შესაბამისი კვადრატები, ანუ {1: 1, 2: 4, 3: 9...}, არ დაწეროთ ხელით, გამოიყენეთ ციკლი


dict = {}

for i in range(1, 11):
    dict[i] = i ** 2

print(dict)

print("------------------------------------------------------------------------------------")




# 2. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება ხილის სახელს, მანამ სანამ, მომხმარებელი არ შეიყვანს სიტყვას stop,
# ამის შემდეგ გამოიტანეთ დიქტის სახით ხილის დასახელება და ველიუ იქნება რამდენჯერაც შეიყვანა ეს ხილი, 
# მაგალითად:
#    Enter your favorite fruit: banana
#    Enter your favorite fruit: apple
#    Enter your favorite fruit: banana
#    Enter your favorite fruit: stop
# შედეგი:
# {'banana': 2, 'apple': 1}

fruits_dict = {}

while True:
    fruit = input("Enter your favorite fruit: ")

    if fruit.lower() == "stop":
        break

    fruits_dict[fruit] = fruits_dict.get(fruit, 0) + 1
   
    print(fruits_dict)

print("------------------------------------------------------------------------------------")
