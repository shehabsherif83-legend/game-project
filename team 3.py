import random
inventory = []
gold=0
def story_mode():
    print("===== CALL OF DUTY BLACK OPS 3 : STORY MODE =====")

    name = input("Enter your soldier name: ")

    print("\nWelcome Soldier", name)
    print("Your mission is to infiltrate the enemy base and steal secret files.\n")

    print("You arrive at the enemy base.")
    print("1 - Enter from the front gate")
    print("2 - Sneak through the back door")

    choice = input("Choose (1 or 2): ")

    if choice == "1":
        print("\nYou entered from the front gate.")
        print("Enemy soldiers saw you!")

        print("1 - Fight the enemies")
        print("2 - Run away")

        action = input("Choose (1 or 2): ")

        if action == "1":
            print("\nYou defeated the enemies!")
            print("You found the secret files.")
            print("MISSION SUCCESS")
        else:
            print("\nYou tried to run.")
            print("The enemies captured you.")
            print("MISSION FAILED")

    elif choice == "2":
        print("\nYou sneaked through the back door.")
        print("You found a control room.")

        print("1 - Hack the computer")
        print("2 - Ignore and continue")

        action2 = input("Choose (1 or 2): ")

        if action2 == "1":
            print("\nYou hacked the security system.")
            print("Alarms disabled!")
            print("You stole the secret files.")
            print("MISSION SUCCESS")
        else:
            print("\nAlarm triggered!")
            print("Enemies surrounded you.")
            print("MISSION FAILED")

    else:
        print("Invalid choice. Mission aborted.")
        

def multiplayer():
    global gold 
    print("Welcome in Multiplayer mode")
    
    player1 = {"name": "Player1","health": 100}

    player2 = {"name": "Player2","health": 100}

    monster = {"name": "the Boss","health": 150}
    
    while monster["health"] > 0 and (player1["health"] > 0 or player2["health"] > 0):

        print("Monster Health:", monster["health"])
        print("Player1 Health:", player1["health"])
        print("Player2 Health:", player2["health"])

        print("\n1- Player1 attack")
        print("2- Player2 attack\n")

        choice = input("Choose attacker: ")
        damage = random.randint(15,50)

        if choice == "1" and player1["health"] > 0:
            monster["health"] -= damage
            print("Player1 attacked the monster\n")

        elif choice == "2" and player2["health"] > 0:
            monster["health"] -= damage
            print("Player2 attacked the monster\n")

        else:
            print("Invalid choice")

        if monster["health"] > 0:
            target = random.choice(["p1", "p2"])

            if target == "p1" and player1["health"] > 0:
                player1["health"] -=damage
                print("Monster attacked Player1\n")

            elif target == "p2" and player2["health"] > 0:
                player2["health"] -=damage
                print("Monster attacked Player2\n")
        if player1["health"] <0  :
         player1["health"]=0 

        if player2["health"] <0  :
         player2["health"]=0 

    if monster["health"] <= 0:
        gold+=random.randint(50,200)
        print("Players win")

    else:
        print("Monster wins")

        
def show_inventory():
    print("\n--- INVENTORY ---")
    for item in inventory:
        print("-", item)
    

def Shop():
    global gold, inventory
    products = {
        "sword": 150,
        "shield": 100,
        "potion": 50,
        "bow": 120
    }

    print("\n" + "="*30)
    print("WELCOME TO THE ADVENTURE SHOP")
    print("="*30)

    while True:
        print(f"\nYour Current Gold: ${gold}")
        print("Available Items:")
        for item, price in products.items():
            print(f"- {item.capitalize()}: ${price}")

        choice = input("\nWhat would you like to buy? (type 'exit' to finish): ").lower().strip()

        if choice == 'exit':
            print(f"\nFinal Inventory: {inventory}")
            print("Good luck on your next battle!")
            break

        if choice in products:
            if gold >= products[choice]:
                gold -= products[choice]
                inventory.append(choice)
                print(f"Success! Added {choice} to your inventory.")
            else:
                print("Error: Not enough gold!")
        else:
            print("Error: Item not found in shop.")

def menu():
    while True:
        print("\n===== GAME MENU =====")
        print("1 - Story Mode")
        print("2 - Multiplayer")
        print("3 - Inventory")
        print("4 - Shop")
        print("5 - Exit")

        choice = input("Select option: ")

        if choice == "1":
            story_mode()

        elif choice == "2":
            multiplayer()

        elif choice == "3":
            show_inventory()

        elif choice == "4":
            Shop()

        elif choice == "5":
            print("Exiting game...")
            break

        else:
            print("Invalid option.")

menu()
