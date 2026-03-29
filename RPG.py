import random

def create_character():
    name = input("Введи ім'я героя: ")
    player = {
        "name": name,
        "hp": 100,
        "attack": 15,
        "gold": 0
    }
    return player

def show_status(player):
    print("\n--- Статус ---")
    print("Ім'я:", player["name"])
    print("HP:", player["hp"])
    print("Атака:", player["attack"])
    print("Золото:", player["gold"])


def player_choice():
    print("\n1. Атакувати")
    print("2. Захист")
    print("3. Втекти")

    while True:
        try:
            choice = int(input("Обери дію: "))
            if choice in [1, 2, 3]:
                return choice
            else:
                print("Введи 1, 2 або 3")
        except:
            print("Введи число!")

def fight(player):
    enemy_hp = random.randint(30, 60)
    enemy_attack = random.randint(5, 12)

    print("\nЗ'явився ворог!")

    while enemy_hp > 0 and player["hp"] > 0:
        print("\nHP героя:", player["hp"], "| HP ворога:", enemy_hp)

        choice = player_choice()

        if choice == 1:
            damage = player["attack"] + random.randint(-3, 3)
            enemy_hp -= damage
            print("Ти вдарив ворога на", damage)

        elif choice == 2:
            print("Ти захищаєшся (менше урону)")
            enemy_attack = enemy_attack // 2

        elif choice == 3:
            print("Ти втік!")
            return player
        
        if enemy_hp > 0:
            player["hp"] -= enemy_attack
            print("Ворог вдарив тебе на", enemy_attack)

    if player["hp"] > 0:
        gold = random.randint(10, 30)
        player["gold"] += gold
        print("Ти переміг! +", gold, "золота")
    else:
        print("Ти програв...")

    return player

def end_game(player):
    print("\n--- Кінець гри ---")
    print("Гравець:", player["name"])
    print("Золото:", player["gold"])

    if player["hp"] <= 0:
        print("Ти загинув...")
    else:
        print("Ти переміг гру!")

def main():
    player = create_character()

    while True:
        show_status(player)

        print("\nЩо далі?")
        print("1. Йти далі (бій)")
        print("2. Вийти з гри")

        try:
            choice = int(input("Вибір: "))
        except:
            print("Введи число!")
            continue

        if choice == 1:
            player = fight(player)

            if player["hp"] <= 0:
                break

            if player["gold"] >= 100:
                print("🎉 Ти зібрав 100 золота!")
                break

        elif choice == 2:
            break
        else:
            print("Невірний вибір")

    end_game(player)


if __name__ == "__main__":
    main()