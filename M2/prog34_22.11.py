player = ["Ninja_2011", 15, 100, 250, "Маг", 3]
print(player)
print(player[0])

player = {
    "name": "Ninja_2011",
    "level": 15,
    "hp": 100,
    "gold": 250,
    "class": "Маг",
    "exp": 3,
}
print(player)

print(
    player.get("silver", "Цей ключ відсутній")
)  # якщо ключа немає, повертає значення за замовчуванням
player["hp"] -= 25
print(player["hp"])
player["gold"] = 400
player["silver"] = 50
print(player)

gold = player.pop("gold")  # видаляє ключ і повертає його значення
print(gold)
print(player)
