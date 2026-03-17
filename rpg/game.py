import random
from typing import Optional

try:
    from rpg.character import Character
    from rpg.enemies import make_enemy
except ImportError:
    from character import Character
    from enemies import make_enemy

DEFAULT_HERO_HP = 100
DEFAULT_HERO_DMG = 20
INITIAL_POTIONS = 3

LOCATIONS = {
    "forest": {
        "description": "Вы в тёмном лесу.",
        "enemies": [
            (1, "На тропе — Гоблин!"),
            (2, "За деревьями виднеется Орк."),
        ],
    },
    "cave": {
        "description": "Вы вошли в пещеру.",
        "enemies": [
            (0, "Вас встречает Слайм!"),
            (1, "Дальше в пещере — Гоблин."),
        ],
    },
}
DRAGON_ENCOUNTER = (3, "Впереди логово Дракона. Войти? (да/нет)")


def game_over(score: int) -> None:
    print("\nПоражение. Игра окончена.")
    print(f"Набрано очков: {score}")


def _try_escape(escape_power: int) -> bool:
    chance = max(10, min(80, 70 - escape_power // 2))
    return random.randint(1, 100) <= chance


def battle(
    hero: Character,
    enemy: Character,
    enemy_score: int,
    current_score: int,
    escape_power: int = 50,
) -> tuple[Optional[bool], int]:
    score = current_score
    round_num = 1
    while hero.alive and enemy.alive:
        print(f"\n--- Раунд {round_num} ---")
        print(f"Ваше HP: {hero.hp}  |  {enemy.name} HP: {enemy.hp}  |  Зелья: {hero.potions}")
        print("Ваш ход:  1 — Атака  2 — Защита  3 — Зелье  4 — Побег")
        choice = input("Выбор (1–4): ").strip()
        if choice == "2":
            hero.defending = True
            print("Вы встали в защиту. Следующий удар врага будет слабее.")
        elif choice == "3":
            if hero.use_potion():
                pass
            else:
                round_num -= 1
                input("Нажмите Enter...")
                continue
        elif choice == "4":
            if _try_escape(escape_power):
                print("Вам удалось сбежать!")
                return None, score
            print("Побег не удался!")
        else:
            hero.attack(enemy)
        if not enemy.alive:
            break
        print("Ход врага:")
        enemy.attack(hero)
        round_num += 1
        input("Нажмите Enter для следующего раунда...")
    if hero.alive and not enemy.alive:
        score += enemy_score
        print(f"\nПобеда! +{enemy_score} очков. Всего очков: {score}")
        return True, score
    if hero.alive:
        return None, score
    return False, score


def run_location_encounters(
    hero: Character,
    location_key: str,
    score: int,
) -> Optional[int]:
    loc = LOCATIONS.get(location_key)
    if not loc:
        return score
    for enemy_index, encounter_text in loc["enemies"]:
        print(f"\n{loc['description']} {encounter_text}")
        result = make_enemy(enemy_index)
        if result is None:
            continue
        enemy, pts, power = result
        won, score = battle(hero, enemy, pts, score, escape_power=power)
        if won is False:
            game_over(score)
            return None
    return score


def main() -> None:
    score = 0
    print("=" * 50)
    print("  КОНСОЛЬНАЯ RPG")
    print("=" * 50)
    name = input("\nВведите имя героя: ").strip() or "Герой"
    hero = Character(
        name,
        DEFAULT_HERO_HP,
        DEFAULT_HERO_DMG,
        max_hp=DEFAULT_HERO_HP,
        potions=INITIAL_POTIONS,
    )
    print(f"\nДобро пожаловать, {name}! HP: {hero.hp}, Урон: {hero.dmg}, Зелья: {hero.potions}")

    print("\nВы на развилке. Куда идти?")
    print("  1 — Тёмный лес")
    print("  2 — Пещера")
    choice1 = input("Ваш выбор (1 или 2): ").strip()

    location_key = "cave" if choice1 == "2" else "forest"
    score = run_location_encounters(hero, location_key, score)
    if score is None:
        return

    dragon_index, prompt = DRAGON_ENCOUNTER
    print(f"\n{prompt}")
    choice2 = input("Ваш выбор: ").strip().lower()
    if choice2 in ("да", "yes", "y", "д"):
        print("\nДракон атакует!")
        result = make_enemy(dragon_index)
        if result is not None:
            enemy, pts, power = result
            won, score = battle(hero, enemy, pts, score, escape_power=power)
            if won:
                print("\n" + "=" * 50)
                print("  ПОБЕДА! Вы победили Дракона!")
                print(f"  Итог очков: {score}")
                print("=" * 50)
            else:
                game_over(score)
        else:
            print(f"Набрано очков: {score}")
    else:
        print("\nВы решили не рисковать. Игра завершена.")
        print(f"Набрано очков: {score}")


if __name__ == "__main__":
    main()
