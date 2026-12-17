number_1 = int(input("Podaj liczbę 1."))
number_2 = int(input("Podaj liczbę 2."))

operation = int(input("Podaj operację (+, -, *, /)"))

if operation == "+":
    print(number_1 + number_2)
elif operation == "-":
    print(number_1 - number_2)
    # test
else:
    print("Nieprawidłowa operacja")