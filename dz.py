text = input("Введите строку: ")

letters = 0
digits = 0
symbols = 0
number_sum = 0
num = ""

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
        num += ch
    else:
        symbols += 1
        if num:
            number_sum += int(num)
            num = ""

if num:
    number_sum += int(num)

print("Букв:", letters)
print("Цифр:", digits)
print("Символов:", symbols)
print("Сумма чисел:", number_sum)
print("Верхний регистр:", text.upper())
