import random

print("генерации пароля")

while True:
    dlina = input("напиши длину пароля (от 8 до 16): ")

    if not dlina.isdigit():
        print("ошибка! Нужно ввести число")
        continue

    dlina = int(dlina)

    if dlina < 8 or dlina > 16:
        print("ошибка!")
        continue

    break


bukvi = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
cifri = "0123456789"
simvoli = "!@#$%^&*()-_=+?<>/"
vse = bukvi + cifri + simvoli


parol = ""
for i in range(dlina):
    parol += random.choice(vse)

print("Ваш пароль:", parol)
