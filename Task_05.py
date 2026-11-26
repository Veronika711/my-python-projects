# დაწერეთ პროგრამა, რომელიც: მომხმარებელს შეაყვანინებს ორ რიცხვს.
# ორივე მნიშვნელობას გადააქცევს float ტიპად. გამოთვლის პირველის მეორეზე გაყოფას.
# გამოიყენეთ try/except/else/finally.
# დაიჭირეთ: ValueError, ZeroDivisionError, ამოუცნობი ერორი.
# თუ ყველაფერი წარმატებით შესრულდა, გამოტანეთ შედეგი.
# ყოველთვის დაიბეჭდოს: "პროგრამა დასრულდა"

try:

    a = input("num1: ")
    b = input("num2: ")

    a = float(a)
    b = float(b)

    result = a / b

except ValueError:
    print("Enter only numbers!")
except ZeroDivisionError:
    print("You cannot divide by zero!")
except Exception as err:
    print("Undefined Error: ", err)
else:
    print(f"Result: {result}")
finally:
    print("პროგრამა დასრულდა")
