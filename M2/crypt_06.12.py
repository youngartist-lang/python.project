# абвгґдеєжзиіїйклмнопрстуфхцчшщьюя
# ьюяабвгґдеєжзиіїйклмнопрстуфхцчшщ
alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
big_alphabet = alphabet.upper()

print("===Сектретний шифр===")
message = input("Введи секретну фразу: ")
while True:
    answer = input("Введи ключ числом: ")
    if answer.isdigit() and int(answer) % 33 != 0:
        shift = int(answer)
        break
    else:
        print("Ви ввели не число або кратне 33.")
# shift = 14
secret = ""

for letter in message:
    if letter in alphabet:
        position = alphabet.index(letter)
        new_position = (position + shift) % len(alphabet)
        secret += alphabet[new_position]
    elif letter in big_alphabet:
        position = big_alphabet.index(letter)
        new_position = (position + shift) % len(big_alphabet)
        secret += big_alphabet[new_position]
    else:
        secret += letter
print(secret)
