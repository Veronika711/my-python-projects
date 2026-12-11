# 1. მოცემულია ტექსტი:
# sentence = "Python is an interesting programming language"
# შეასრულეთ შემდეგი მოქმედებები:

sentence = "Python is an interesting programming language"

# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
print(len(sentence))

# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
print(sentence[:10])

# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
print(sentence[-10:])

# 4. შეცვალეთ interesting სიტყვით powerful.
sentence_new = sentence.replace("interesting", "powerful")

# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
print(sentence_new.upper())

# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print(sentence_new.lower())

print("\n")




# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
# - name
# - surname
# - age
# - city
# - favorite_language
# - hobby

name = input(" - name: ")
surname = input(" - surname: ")
age = input(" - age: ")
city = input(" - city: ")
favorite_language = input(" - favorite_language: ")
hobby = input(" - hobby: ")

# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
print("\n")
print("="*10 + " MY PROFILE " + "="*10)
print("\n")

print("Name: ", name + " " + surname)
print("Age: ", age)
print("City: ", city)
print("Favorite programming language: ", favorite_language)
print("Hobby: ", hobby)

print("\n")
print("="*32)
