import random

number = random.randint(1, 100)
attempts = 0

print("Гра 'Вгадай число!'")
print("Я загадав число від 1 до 100.")

while True:
    guess = int(input("Введіть ваше число: "))
    attempts += 1

    if guess < number:
        print("Загадане число більше!")
    elif guess > number:
        print("Загадане число менше!")
    else:
        print("Вітаю! Ви вгадали число!")
        print("Кількість спроб:", attempts)
        break
