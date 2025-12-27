print("Банковский расчёт с процентами")

vklad = float(input("сумму вклада: "))
procent = float(input("годовой процент: "))
mes = int(input("количество месяцев: "))

for i in range(mes):
    pribavka = vklad * (procent / 100) / 12
    vklad = vklad + pribavka

print("Итоговая сумма через", mes, "месяцев =", round(vklad, 2))
