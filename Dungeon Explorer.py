#Project - Dungeon Explorer
import sys
import random as rand

MAX_VICTORIES = 10 # Current max room limit, not hardcoded

#Enemy list setup - [NAME,HP,DEF,ACC,DMG]
WEAK_SET = [[""],["",],["",],["",],["",]]
MEDIUM_SET = [[]]
STRONG_SET = [[]]

def startingMenu():
    print("""<===]-- RuneScape Dungeons --[===>
1. New Game
2. Load Game
3. Exit""")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            break
        except TypeError:
            print("Invalid input, try again.")
    if choice == 1:
        name,health,gold,victories,inventory,gear,className = newgame()
        return name,health,gold,victories,inventory,gear,className
    elif choice == 2:
        loadgame()
    elif choice == 3:
        print("See you next time!")
        sys.exit()

def newgame():
    print("<===]-- RuneScape Dungeons --[===>")
    name = input("Enter username: ")
    health = 99
    gold = 0
    victories = 0
    inventory = []
    # Gear format -> [NAME,DEF,ACC(ADDITIVE),DMG(ADDITIVE)]
    # Gear list of lists format -> [[WEAPON],[HAT],[CHEST],[LEGS]]
    print("""Choose a class:
1. Warrior
2. Ranger
3. Mage""")
    while True:
        try:
            characterClass = int(input("Enter your choice: "))
            break
        except ValueError:
            print("Invalid input, try again.")
    if characterClass == 1: # Warrior
        gear = [["Iron Scimitar",0,10,5],
                ["Iron Full Helm",3,0,0],
                ["Iron Platebody",4,0,0],
                ["Iron Platelegs",4,0,0]]
        className = "Warrior"
    elif characterClass == 2: # Ranger
        gear = [["Oak Shortbow",0,12,4],
                ["Coif",1,1,0],
                ["Studded Body",2,2,0],
                ["Studded Chaps",2,2,0]]
        className = "Ranger"
    elif characterClass == 3: # Mage
        gear = [["Magic Staff",0,10,5],
                ["Wizard Hat",0,2,0],
                ["Wizard Robe",1,3,0],
                ["Wizard Skirt",1,3,0]]
        className = "Mage"

    return name,health,gold,victories,inventory,gear,className
        
def getStats(gear):
    totalDef = totalAcc = maxDmg = 0
    for i in range(len(gear)):
        totalDef += gear[i][1]
        totalAcc += gear[i][2]
        maxDmg += gear[i][3]
    gearStats = [totalDef,totalAcc,maxDmg]
    return gearStats

def getEncounter():
    fate = rand.randint(1,1000)
    # Encounters - Monsters (50%) Treasure (15%) Supplies[Food] (15%) Dead Adventurer (10%) Empty Room (9.9%) MegaRare (0.1%)
    if fate < 500:
        return "monster"
    elif fate < 650:
        return "treasure"
    elif fate < 800:
        return "supplies"
    elif fate < 900:
        return "corpse"
    elif fate < 1000:
        return "empty"
    elif fate == 1000: #Jackpot!
        return "jackpot"

def getMonster(victories):
    # Monster sets are based on victories - more victories = stronger enemies
    # This is because more victories = better gear = stronger player
    
    if victories < 3: #Weak set
        pass
    elif victories < 6: #Medium set
        pass
    elif victories < MAX_VICTORIES: #Strong set, space for more sets
        pass
    
def explore(health,gold,victories,inventory,gear):
    if victories == MAX_VICTORIES-1:
        boss = getBoss()
    encounter = getEncounter()
    if encounter == "monster":
        monster = getMonster(victories)
        combat(monster)
    elif encounter == "treasure":
        treasure = getTreasure()
    elif encounter == "supplies":
        supplies = getSupplies()
    elif encounter == "corpse":
        corpse = getLoot()
    elif encounter == "empty":
        print("""You enter the room and see a sign. It reads:
'This place is not a place of honour.
No highly esteemed deed is commemorated here.
Nothing valued is here.'
Unsettled, and bereft of gain, you forge onwards.""")
    elif encounter == "jackpot":
        jackpot = getMega()
        

def main():
    phoenixNeck = False
    name,health,gold,victories,inventory,gear,className = startingMenu()

    while True:
        print(f"""<===]-- RuneScape Dungeons --[===>
Player: {name}
Class: {className}
Health: {health}
Gold: {gold}
Victories: {victories} / {MAX_VICTORIES}

1. Explore Next Room
2. View Inventory / Heal
3. View Gear
4. Save Game
5. Quit Game
""")

        gearStats = getStats(gear) #DEF,ACC,DMG
        if victories == MAX_VICTORIES-1:
            print(f"""A wizard appears in front of you!
He is clad in beige robes, sporting a blue partyhat and glasses,
and his beard is long and well-kept.
With a booming voice he proclaims:
'Salutations, {name}!
I've been watching you in your adventures - very well done.
However, one room still remains.
The next room contains a challenge far greater than any you've faced thus far.
Here, this is my gift to you.'
The wizard hands you a golden necklace embedded with a shimmering diamond.
You slip the necklace around your neck and fasten it.
The wizard continues: 'That necklace will save your life, but only once.
Prepare thyself, and may fate shine upon you.'
The wizard disappears in a puff of smoke.
Emboldened, you continue onwards.""")
            phoenixNeck = True
        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                break
            except ValueError:
                print("Invalid input, try again.")

        if choice == 1: #Explore
            """ TEST CODE
            foundFish = ["Swordfish",16]
            inventory.append(foundFish)
            health -= 1
            """
            explore(health,gold,victories,inventory,gear)
            
        elif choice == 2: #Inventory AND Healing
            if inventory == []:
                print("Your inventory is empty.")
            else:
                print(f"<===]-- INVENTORY --[===>")
                for i,item in enumerate(inventory):
                    print(f"{i+1}. {item[0]}")
                if health >= 99:
                    print("You cannot heal as you are full health.")
                else:
                    while True:
                        try:
                            healChoice = input("Would you like to heal? (y/n): ")
                            break
                        except ValueError:
                            print("Invalid choice, try again.")

                    if healChoice.lower() == "y":
                        while True:
                            try:
                                healIndex = int(input("Enter item # to consume [0 to exit]: "))
                                if healIndex > 0 and healIndex <= len(inventory) and health < 99:
                                    health += inventory[healIndex-1][1] #food format: [Name,HealValue]
                                    if health > 99:
                                        health = 99
                                    consumed = inventory.pop(healIndex-1)
                                    print(f"{consumed[0]} was consumed, healing {consumed[1]} health.")
                                    print(f"New health total: {health}")
                                elif healIndex == 0:
                                    print("Aborting heal.")
                                    break
                                elif health >= 99:
                                    print("You are already full health, exiting inventory.")
                                    break
                                else:
                                    print("Invalid choice try again.")
                            except ValueError:
                                print("Invalid choice, try again.")
                
            
    
        elif choice == 3: #Gear
            print(f"""You are wielding a(n) {gear[0][0]}.
Your head is protected by a(n) {gear[1][0]}.
Your chest is protected by a(n) {gear[2][0]}.
Your legs are protected by a(n) {gear[3][0]}.
Gear Stats: Defence[{gearStats[0]}] Accuracy[{gearStats[1]}] Damage[{gearStats[2]} Max]""")
        
        elif choice == 4: #Save
            pass

        elif choice == 5: #Quit
            print("Thanks for playing! See you next time.")
            sys.exit()

if __name__ == "__main__":
    main()
