# QUEST OF THE CODE REALM

print("=========================================")
print("       QUEST OF THE CODE REALM")
print("=========================================")
print("")
print("A dark shadow is spreading across the kingdom.")
print("A brave hero must rise and save the land.")
print("")


# Character Creation

hero_name = input("What is your hero's name? ")

print("")
print("Choose your class:")
print("1. Warrior")
print("2. Mage")
print("3. Rogue")

hero_class = input("Enter your choice: ")

hp = 0
gold = 0


if hero_class == "1":
    hero_class = "Warrior"
    hp = 35
    gold = 10

elif hero_class == "2":
    hero_class = "Mage"
    hp = 25
    gold = 15

elif hero_class == "3":
    hero_class = "Rogue"
    hp = 30
    gold = 25

else:
    print("Wrong choice. You become a Warrior.")
    hero_class = "Warrior"
    hp = 35
    gold = 10


print("")
print("------------------------------")
print("Hero Name:", hero_name)
print("Class:", hero_class)
print("HP:", hp)
print("Gold:", gold)
print("------------------------------")

# Village

print("")
print("You arrive at Maple Hollow village.")
print("People are scared because monsters are appearing.")
print("")

print("What will you do?")
print("1. Go directly to the forest")
print("2. Rest at the inn")
print("3. Ask villagers for information")

choice = input("Choose: ")


if choice == "1":
    print("You walk towards the dark forest.")

elif choice == "2":

    if gold >= 5:
        hp = hp + 5
        gold = gold - 5
        print("You rested at the inn.")
        print("HP increased by 5.")

    else:
        print("You don't have enough gold.")

elif choice == "3":
    print("The villagers tell you about a dangerous goblin.")

else:
    print("You waste time and move forward.")

# First Battle

print("")
print("A Goblin Scout appears!")
print("Defeat it to continue.")

enemy_hp = 15


while hp > 0 and enemy_hp > 0:

    print("")
    print("Your HP:", hp)
    print("Goblin HP:", enemy_hp)

    print("1. Attack")
    print("2. Run away")

    action = input("Choose: ")


    if action == "1":

        enemy_hp = enemy_hp - 5
        hp = hp - 3

        print("You attack the goblin!")
        print("The goblin attacks back.")

    elif action == "2":

        print("You escaped.")
        break

    else:

        print("You got confused!")
        hp = hp - 2


if enemy_hp <= 0:

    print("")
    print("You defeated the Goblin!")
    gold = gold + 10

elif hp <= 0:

    print("")
    print("You were defeated.")
    print("Game Over.")
    exit()

else:

    print("You escaped from the battle.")


# Shop

print("")
print("You find a small shop.")

potions = 0
shopping = True


while shopping == True:

    print("")
    print("Gold:", gold)
    print("Potions:", potions)

    print("1. Buy Potion (5 gold)")
    print("2. Leave Shop")

    shop_choice = input("Choose: ")


    if shop_choice == "1":

        if gold >= 5:

            gold = gold - 5
            potions = potions + 1

            print("You bought a potion.")

        else:

            print("Not enough gold.")


    elif shop_choice == "2":

        shopping = False

    else:

        print("Invalid choice.")


# Trial Gauntlet

print("")
print("The Trial Gauntlet begins!")

hero_alive = True


for wave in range(1,4):

    if hero_alive == False:
        break


    enemy_hp = 8 * wave

    print("")
    print("Wave", wave, "enemy appears!")
    

    while hp > 0 and enemy_hp > 0:

        print("")
        print("Your HP:", hp)
        print("Enemy HP:", enemy_hp)
        print("Potions:", potions)

        print("1. Attack")
        print("2. Drink Potion")

        action = input("Choose: ")


        if action == "1":

            enemy_hp = enemy_hp - 6
            hp = hp - (2 + wave)

            print("You attack!")


        elif action == "2":

            if potions > 0:

                hp = hp + 10
                potions = potions - 1

                print("You drink a potion.")

            else:

                print("No potions left.")


    if hp <= 0:

        hero_alive = False
        print("You lost in the gauntlet.")


# Final Boss1


if hero_alive == True:


    print("")
    print("================================")
    print("THE FINAL BOSS APPEARS!")
    print("The Shadow Dragon attacks!")
    print("================================")


    boss_hp = 50


    while hp > 0 and boss_hp > 0:


        print("")
        print("Your HP:", hp)
        print("Boss HP:", boss_hp)

        print("1. Attack")
        print("2. Potion")
        print("3. Special Move")


        action = input("Choose: ")


        if action == "1":

            boss_hp = boss_hp - 7
            hp = hp - 5

            print("You attack the dragon.")


        elif action == "2":

            if potions > 0:

                hp = hp + 10
                potions = potions - 1

                print("You heal yourself.")

            else:

                print("No potions left.")


        elif action == "3":


            if hero_class == "Mage":

                boss_hp = boss_hp - 12
                print("You cast a powerful fire spell!")


            elif hero_class == "Warrior":

                boss_hp = boss_hp - 10
                hp = hp - 2
                print("You use a powerful sword strike!")


            elif hero_class == "Rogue":

                boss_hp = boss_hp - 15
                print("You attack from the shadows!")



        else:

            print("You hesitate.")
            hp = hp - 3



    print("")


    if boss_hp <= 0:

        print("================================")
        print("YOU WON THE GAME!")
        print(hero_name, "the", hero_class, "saved the kingdom!")
        print("================================")


    else:

        print("The Shadow Dragon defeated you.")
        print("The kingdom remains in darkness.")


else:

    print("")
    print("Your adventure ended before reaching the boss.")
