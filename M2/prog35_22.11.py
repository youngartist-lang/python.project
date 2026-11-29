player = {
    "name": "Ninja_2011",
    "class": "Маг",
    "level": 15,
    "hp": 80,
    "gold": 250,
    "inventory": ["Посох", "Зілля здоров'я"],
}
print("===Карта гравця===")
print(f"Гравець: {player['name']} {player['class']}, рівень: {player['level']}")
print(f"HP: {player['hp']}, Золото: {player['gold']}")
print(f"Броня: {player.get('armor', 'немає')}")

print("\n===Крамниця===")
print("\n Зілля здоров'я - 50 золота")
print("Купити зілля здоров'я? (так/ні)")
answer = input().lower()
if answer == "так":
    if player["gold"] >= 50:
        player["gold"] -= 50
        player["inventory"].append("Зілля здоров'я")
        print("Ви купили зілля здоров'я!")
    else:
        print("У вас недостатньо золота.")
else:
    print("Ви відмовились від покупки.")
print(f"Золото: {player['gold']}, Інвентар: {player['inventory']}")
