alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
big_alphabet = alphabet.upper()
message = "Йш гмяц вабкмф? Еяпхья укмгбк юк абянґщйюшґ!"

freq = {
    "о": 94,
    "а": 72,
    "н": 65,
    "и": 61,
    "і": 58,
    "в": 54,
    "т": 53,
    "е": 49,
    "р": 46,
    "с": 42,
    "к": 39,
    "л": 36,
    "д": 33,
    "у": 33,
    "м": 31,
    "п": 29,
    "з": 23,
    "я": 21,
    "ь": 19,
    "г": 16,
    "б": 16,
    "ч": 15,
    "х": 12,
    "ж": 9,
    "й": 9,
    "ц": 9,
    "ш": 8,
    "ю": 8,
    "ї": 8,
    "є": 4,
    "щ": 4,
    "ф": 3,
    "ґ": 1,
}

for key in range(1, 33):
    candidate = ""
    for letter in message:
        if letter in alphabet:
            candidate += alphabet[(alphabet.index(letter) - key) % 33]
        elif letter in big_alphabet:
            candidate += big_alphabet[(big_alphabet.index(letter) - key) % 33]

        else:
            candidate += letter
    print(f"Ключ: {key}: {candidate}")

candidates = {}
scores = {}
for key in range(1, 33):
    candidate = ""
    score = 0
    for letter in message:
        if letter in alphabet:
            new_letter = alphabet[(alphabet.index(letter) - key) % 33]
        elif letter in big_alphabet:
            new_letter = big_alphabet[(big_alphabet.index(letter) - key) % 33]
        else:
            new_letter = letter
        candidate += new_letter
        score += freq.get(new_letter.lower(), 0)
    candidates[key] = candidate
    scores[key] = score

print("Найімовірніші варіанти:")
rating = scores.copy()
for place in range(1, 4):
    best_key = 0
    best_score = -1
    for key, score in rating.items():
        if score > best_score:
            best_key = key
            best_score = score
print(f"{place}. ключ {best_key}: {candidates[best_key]}")
del rating[best_key]
