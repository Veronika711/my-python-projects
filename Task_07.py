# 1. შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, 
# გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!


from random import randint

lst = [randint(-1000, 1000) for i in range(10)]
lng = len(lst)

print(lst)

s = lst[0]

for j in range(1,lng):
    s += lst[j]
print("Sum = ", s) 

avg = s / lng

print("Average = ", round(avg,2))
print("----------------------------------------------------------------------------------------")


# 2. მოცემულია სია ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1], დაწერეთ ლოგიკა, 
# როემლიც ამ ლისტში დატოვებს უნიკალურ ელემენტებს, ანუ არ განმეორდება ელემენტები. 
# არ გამოიყენოთ set!

lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

uniq = []

for i in lst:
    if i not in uniq:
        uniq.append(i)
print(uniq)

print("----------------------------------------------------------------------------------------")



# 3. დააგენერირეთ 20 ელემენტიანი რიცხვების სია, რომელიც შევსებული იქნება -50 დან 50-მდე შემთხვევითი რიცხვებით 
# და შექმენით მეორე სია, რომელიც პირველი სიიდან იქნება შევსებული მხოლოდ ლუწი რიცხვებით და დაბეჭდეთ ორივე სია.

from random import randint

lst = [randint(-50,50) for i in range(20)]
print("lst:" ,lst)

lst_even = []

lst_even = [i for i in lst if i % 2 == 0]
print("lst_even:", lst_even) 

print("----------------------------------------------------------------------------------------")




# 4. მოცემულია სია:

# (სახელი, გვარი, ასაკი)

# დაწერეთ უსასრულო ციკლი, რომელშიც მომხმარებელს ჰკითხავთ სახელს, 
# თუ სახელი იქნება მოცემულ სიაში, შემდეგ ჰკითხეთ გვარი და გვარიც თუ იქნება,დაბეჭდეთ მისი ასაკი, 
# ხოლო თუ არ იქნება სახელი დაბეჭდეთ რომ არ არის მოცემული სახელი, შესაბამისად გვარი აღარ ჰკითხოთ, 
# ანალოგიურად მოიქეცით გვარის კითხვის შემთხვევაშიც. 
# ციკლი უნდა გაჩერდეს იმ შემთხვევაში თუ მომხმარებელი შემოიყვანს სიტყვას "stop".


persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33), 
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    f_name = input("Enter first name: ").strip().capitalize()

    if f_name.lower() == "stop":
        break

    found_name = False

    for per in persons:
        if per[0] == f_name:
            found_name = True
            break

    if not found_name:
        print("- არ არის მოცემული სახელი!")
        continue

    l_name = input("Enter last name: ").strip().capitalize()

    if l_name.lower() == "stop":
        break

    for per in persons:
        if per[0] == f_name and per[1] == l_name:
            print("- Age:", per[2])
            break
    else:
        print("- არ არის მოცემული გვარი!")

print("----------------------------------------------------------------------------------------")

