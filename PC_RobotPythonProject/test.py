def get_positive_int(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            print("Введите корректное число!")
        except ValueError:
            print("Введите число!")
def hours():
    hours = get_positive_int("Сколько часов вы хотите играть(не больше 8!):  ")
    if hours > 8:
        print("Не больше 8 часов!")
    else:
        print("Поняли, спасибо!")


hours()