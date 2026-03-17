from random import randint
from typing import Optional

DEFAULT_HIT_CHANCE = 30
POTION_HEAL = 30


class Character:
    def __init__(
        self,
        name: str,
        hp: int,
        dmg: int,
        max_hp: Optional[int] = None,
        potions: int = 0,
        hit_chance: int = DEFAULT_HIT_CHANCE,
    ):
        self.name = name
        self._max_hp = max_hp if max_hp is not None else hp
        self.hp = max(0, min(hp, self._max_hp))
        self.dmg = dmg
        self.potions = max(0, potions)
        self.hit_chance = hit_chance
        self.defending = False

    def attack(self, target: "Character", hit_chance: Optional[int] = None) -> bool:
        chance = hit_chance if hit_chance is not None else self.hit_chance
        if randint(0, 100) >= chance:
            print("Промах!")
            return False
        damage = self.dmg
        if getattr(target, "defending", False):
            damage = max(1, damage // 2)
            target.defending = False
            print("Защита смягчила удар!")
        target.hp = max(0, target.hp - damage)
        print(f"Попадание! Нанесено {damage} урона.")
        print(f"У {target.name} осталось {target.hp} HP.")
        return True

    def use_potion(self) -> bool:
        if self.potions <= 0:
            print("Зелья закончились!")
            return False
        self.potions -= 1
        old_hp = self.hp
        self.hp = min(self._max_hp, self.hp + POTION_HEAL)
        healed = self.hp - old_hp
        print(f"Зелье использовано. Восстановлено {healed} HP. Осталось зелий: {self.potions}")
        return True

    @property
    def alive(self) -> bool:
        return self.hp > 0
