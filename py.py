# Создайте программу на Python, которая:
# Читает список студентов и предметов.
# Случайно выставляет каждому студенту оценки от 50 до 100.
# Считает средний балл по каждому студенту.
# Выводит результат в виде таблицы и сохраняет в CSV-файл.

# Используйте модуль random для генерации случайных чисел (random.randint(50, 100)).
# Таблицу  делать через библиотеку pandas

# Сохранение таблицы:
# df.to_csv("grades.csv", index=False)


import pandas as pd
import random

student = [
    "Bilal",
    "Aitunuk",
    "Lukas",
    "Meder",
]

predmety = [
    "Algebra",
    "KURs",
    "ru",
    "en",
]

data = {}

for s in student:
    grades = [random.randint(50, 100) for _ in predmety]
    data[s] = grades

df = pd.DataFrame(data, index=predmety).T

df['Средний балл'] = df[predmety].mean(axis=1).round(2)

print(df)

df.to_csv("grades.csv", sep=';')