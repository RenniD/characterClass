# Створимо 3 класи ігрових персонажів: Character -  Воїн, Маг, Стрілець
# *Параметри: імʼя, здоровʼя, основна зброя
# *Метод: attack(), take_damage()
# Воїн - сила
# Маг - мана
# Стрілець - точність 

import random
import time

# === Базовий клас ===
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self, enemy):
        """Базовий метод атаки"""
        print(f"{self.name} атакує {enemy.name}!")

    def take_damage(self, amount):
        """Отримання шкоди"""
        self.health -= amount
        if self.health < 0:
            self.health = 0
        print(f"{self.name} отримав {amount} шкоди. HP: {self.health}")

    def is_alive(self):
        """Перевірка, чи живий персонаж"""
        return self.health > 0


# === Клас Воїна ===
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=120)
        self.strength = 25

    def attack(self, enemy):
        print(f"💪 {self.name} розмахує мечем!")
        damage = random.randint(self.strength - 5, self.strength + 5)
        enemy.take_damage(damage)


# === Клас Мага ===
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=80)
        self.mana = 50

    def attack(self, enemy):
        if self.mana >= 10:
            self.mana -= 10
            damage = random.randint(20, 35)
            print(f"✨ {self.name} кидає вогняну кулю! (мани: {self.mana})")
            enemy.take_damage(damage)
        else:
            print(f"❌ {self.name} не має мани — пропускає хід!")


# === Клас Лучника ===
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=100)
        self.accuracy = 0.8

    def attack(self, enemy):
        print(f"🏹 {self.name} натягує тятиву...")
        time.sleep(0.5)
        if random.random() < self.accuracy:
            damage = random.randint(15, 30)
            print(f"🎯 {self.name} влучив у ціль!")
            enemy.take_damage(damage)
        else:
            print(f"💨 {self.name} промахнувся!")


# === Функція вибору героя ===
def choose_character():
    print("Оберіть свого героя:")
    print("1 — Воїн 💪")
    print("2 — Маг ✨")
    print("3 — Лучник 🏹")

    choice = input("Ваш вибір: ")
    name = input("Введіть ім’я героя: ")

    if choice == "1":
        return Warrior(name)
    elif choice == "2":
        return Mage(name)
    elif choice == "3":
        return Archer(name)
    else:
        print("Невірний вибір! Обрано воїна за замовчуванням.")
        return Warrior(name)


# === Бій між героями ===
def battle(player, enemy):
    print(f"\n⚔️ Бій розпочинається між {player.name} і {enemy.name}! ⚔️\n")
    time.sleep(1)

    turn = 0
    while player.is_alive() and enemy.is_alive():
        attacker = player if turn % 2 == 0 else enemy
        defender = enemy if turn % 2 == 0 else player

        print(f"\n🔹 Хід: {attacker.name}")
        attacker.attack(defender)
        time.sleep(1.2)

        turn += 1

    # Результат бою
    if player.is_alive():
        print(f"\n🏆 {player.name} переміг у бою!")
    else:
        print(f"\n☠️ {player.name} загинув. {enemy.name} переміг!")


# === Основна функція ===
def main():
    print("=== Ласкаво просимо у гру: Бій Героїв ===\n")
    player = choose_character()

    # Комп’ютер випадково обирає героя
    enemy_class = random.choice([Warrior, Mage, Archer])
    enemy = enemy_class("Комп’ютер")

    print(f"\n💥 Ваш противник — {enemy.name} ({enemy_class.__name__})!\n")

    battle(player, enemy)


# Запуск гри
if __name__ == "__main__":
    main()


