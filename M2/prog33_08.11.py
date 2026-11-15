nik = input("Введи свій нік: ")
low = nik.lower()

vowels = 0
digits = 0
for ch in low:
    if ch in "аеиіоуяюєїаеіоиу":
        vowels += 1
    if ch.isdigit():
        digits += 1

print("\n===Аналіз нікнейму===")
print(f"Нік: {nik}")
print(f"Довжина ніка: {len(nik)}")
print(f"Перший символ: {nik[0]}. Останній символ: {nik[-1]}")
print(f"Кількість голосних: {vowels}")
print(f"Кількість цифр: {digits}")
print(f"Дзеркальний нік: {nik[::-1]}")
print(f"Нік капсом: {nik.upper()}")
