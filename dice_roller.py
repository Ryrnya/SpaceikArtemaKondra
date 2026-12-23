"""Генератор случайных бросков кубиков для игровых сессий D&D-клуба."""
import random


def roll(dice: str) -> int:
    """Бросок кубиков в нотации D&D, например '2d6+3' или 'd20'."""
    dice = dice.lower().strip()
    if "+" in dice:
        dice_part, modifier = dice.split("+")
        bonus = int(modifier)
    else:
        dice_part, bonus = dice, 0
    count, sides = dice_part.split("d")
    count = int(count) if count else 1
    sides = int(sides)
    return sum(random.randint(1, sides) for _ in range(count)) + bonus


if __name__ == "__main__":
    print("Проверка атаки (d20):", roll("d20"))
    print("Урон двуручного меча (2d6+3):", roll("2d6+3"))
    print("Огненный шар (8d6):", roll("8d6"))
