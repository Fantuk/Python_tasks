try:
    from rpg.character import Character
except ImportError:
    from character import Character

ENEMIES = [
    {"name": "Слайм", "hp": 30, "dmg": 5, "score": 10, "power": 10},
    {"name": "Гоблин", "hp": 50, "dmg": 12, "score": 25, "power": 25},
    {"name": "Орк", "hp": 80, "dmg": 18, "score": 50, "power": 45},
    {"name": "Дракон", "hp": 120, "dmg": 25, "score": 100, "power": 80},
]


def make_enemy(index: int):
    if index < 0 or index >= len(ENEMIES):
        return None
    e = ENEMIES[index]
    char = Character(e["name"], e["hp"], e["dmg"])
    return char, e["score"], e["power"]
