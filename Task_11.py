# შექმენით ფუნქცია generate_student, რომელსაც გადაეცემა პარამეტრად რიცხვი.
# და faker მოდულის გამოყენებით აგენერირებს სტუდენტის ინფორმაციას და აბრუნებს
# დიქტის სახით, მაგ: 
# {
#     "ID": (რა რიცხვიც გადაეცა პარამეტრად),
#     "first_name": "John",
#     "last_name": "Doe",
#     "age": 25
# }

# რათქმაუნდა სახელები და გვარები ხელით არ უნდა ჩამოწეროთ!
# ასაკი უნდა იყოს 18-დან 80-წლამდე შუალედში შემთხვევითი პრინციპით.

# აუცილებლად გამოიყენეთ type hinting ფუნქციებზე!

from faker import Faker

fake = Faker()

def generate_student(numb: int) -> dict[str, int | str]:

    student = {
        "ID": numb,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": fake.random_int(18, 80)
    }

    return student

cnt = int(input("Enter students quantity: "))

# for i in range(1,cnt+1):
#     print(generate_student(i))

# print("-----------------------------------------------")


# შექმენით მეორე ფუნქცია generate_students, რომელსაც გადაეცემა რიცხვი  და დააბრუნებს ლისტს, 
# რომელშიც იმდენი ელემენტი იქნება, რა რიცხვიც გადაეცა ფუნქციას, ხოლო ელემენტები უნდა იყოს
# პირველი ფუნქციის ანუ generate_student-ის მიერ დაბრუნებული მნიშვნელობები.
# ყურადღება მიაქციეთ იმას,რომ ამ ლისტში არსებული დიქტის აიდები უნდა იწყებოდეს 1დან და ავტომატურად იზრდებოდეს 1ით!


def generate_students(numbs: int) -> list[dict[str, int | str]]:

    # students = []

    # for i in range(1,numbs+1):
    #     students.append(generate_student(i))
    # return students

    return [generate_student(i) for i in range(1, numbs + 1)]

# print(generate_students(cnt))


students_list = generate_students(cnt)

print("generate_student:")
for student in students_list:
    print(student)

print()

from pprint import pprint

print("generate_students_list:")
pprint(students_list, sort_dicts=False)
