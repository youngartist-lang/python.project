import random

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?/"

bag = lower + digits + upper + symbols
print(bag)
password = ""
print("\n===Генератор паролів===")
count_char = int(input("Скільки символів в паролі? "))
for char in range(count_char):
    password += random.choice(bag)
print(password)
