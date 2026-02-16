from datetime import date


def ask_birthday():

    birthday = input("What is your birthday?(Day/Month/FullYear):    ")
    birthday_formated = birthday.split("/")
    print(f"so you where born on {birthday}")

    return (birthday_formated)


def calculate_age():

    birthday = ask_birthday()
    birthday = [int(i) for i in birthday]
    today = date.today()
    today = date.strftime(today, "%d,%m,%Y")
    today = today.split(",")
    today = [int(i) for i in today]

    if (int(today[0]) - int(birthday[0])) < 0:
        today[1] += -1

    if (int(today[1]) - int(birthday[1])) < 0:
        today[2] += -1

    age = (today[2] - birthday[2])

    print(f"you are {age} years old.")

    return


calculate_age()
