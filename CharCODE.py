import random
import time
import sys

# CLASS (OOP)
class Character:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def attack_enemy(self, enemy):
        damage = random.randint(5, self.attack)
        enemy.health -= damage
        print(f"{self.name} attacks {enemy.name} for {damage} damage!")

# FUNCTIONS
def show_status(hero, monster):
    print("\n----------------------")
    print(f"{hero.name} HP: {hero.health}")
    print(f"{monster.name} HP: {monster.health}")
    print("----------------------\n")

def player_turn(hero, monster):
    print("Choose an action:")
    print("1. Attack")
    print("2. Heal")
    print("3. Quit")

    choice = input("> ")

    if choice == "1":
        hero.attack_enemy(monster)
    elif choice == "2":
        heal = random.randint(10, 20)
        hero.health += heal
        print(f"{hero.name} healed for {heal} HP!")
    elif choice == "3":
        print("You quit the game.")
        sys.exit()
    else:
        print("Invalid choice!")

def monster_turn(hero, monster):
    if monster.health > 0:
        time.sleep(1)
        monster.attack_enemy(hero)
        print("Monster attacked you!")

# MAIN GAME LOOP
def main():
    hero = Character("Hero", 100, 20)
    monster = Character("Monster", 100, 15)

    print("Welcome to Hero vs Monster!")

    while True:
        show_status(hero, monster)

        player_turn(hero, monster)

        # Check if monster died
        if monster.health <= 0:
            print("You Win!")
            break

        monster_turn(hero, monster)

        # Check if hero died
        if hero.health <= 0:
            print("Game Over!")
            break

        time.sleep(1)

# RUN GAME
main()

/

Welcome to Hero vs Monster!
Hero HP: 100
Monster HP: 100
Choose an action:
1. Attack
2. Heal
3. Quit
1

Hero attacks Monster for 18 damage!
Monster attacked you!
Hero HP: 85
Monster HP: 82