#Project - Dungeon Explorer
import sys
import random as rand
import pickle

MAX_VICTORIES = 10 # Current max room limit, not hardcoded
PHOENIX_NECK = False
BOSS_FIGHT = False

#Enemy list setup - [NAME,HP,DEF,ACC,DMG]
WEAK_SET = [["Monk of Zamorak",20,18,25,7],["Skeleton",22,20,24,5],["Hobgoblin",24,20,22,5],["Black Knight",25,22,25,5],["Flesh Crawler",18,10,40,5]]
MEDIUM_SET = [["Earth Warrior",28,30,30,10],["Shadow Spider",30,20,35,8],["Jogre",40,25,25,10],["Killerwatt",20,20,50,7],["Giant Scorpion",30,40,30,8]]
STRONG_SET = [["Aviansie",42,40,55,12],["Feral Vampyre",40,30,40,12],["Dagannoth",35,30,40,10],["Jelly",50,35,30,10],["Cave Horror",45,35,45,11]]
BOSS_SET = [["Giant Mole",110,50,50,20],["Dagannoth Supreme",90,40,60,25],["King Black Dragon",100,45,55,25],["Araxxor",100,50,50,20],["Cerberus",95,55,60,23]]
#GEAR - [NAME,DEF,ACC,DMG,SLOT] - WEP,HELM,BODY,LEG (0,1,2,3)

#MITH TIER
DROP_TABLES_GEAR_WEAK = [["Mithril Scimitar",0,30,14,0],["Mithril Full Helm",15,0,0,1],["Mithril Platebody",30,0,0,2],["Mithril Platelegs",25,0,0,3],
                         ["Mystic Air Staff",0,15,16,0],["Ghostly Hood",5,8,0,1],["Ghostly Robe Top",12,12,1,2],["Ghostly Robe Bottom",8,8,0,3],
                         ["Maple Longbow",0,18,12,0],["Robin Hood Hat",8,10,0,1],["Rangers' Tunic",18,16,0,2],["Rangers' Tights",12,12,0,3]]
#ADDY TIER
DROP_TABLES_GEAR_MEDIUM = [["Adamant Scimitar",0,45,19,0],["Adamant Full Helm",22,0,0,1],["Adamant Platebody",40,0,0,2],["Adamant Platelegs",32,0,0,3],
                         ["Slayer's Staff",0,25,25,0],["Mystic Hat",10,12,1,1],["Mystic Robe Top",20,20,2,2],["Mystic Robe Bottom",15,14,1,3],
                         ["Yew Composite Bow",0,32,22,0],["Spined Helm",14,16,1,1],["Spined Body",26,25,1,2],["Spined Chaps",20,20,0,3]]
#RUNE TIER
DROP_TABLES_GEAR_STRONG = [["Rune Scimitar",0,60,25,0],["Rune Full Helm",30,0,0,1],["Rune Platebody",55,0,0,2],["Rune Platelegs",40,0,0,3],
                         ["Saradomin Staff",0,35,35,0],["Infinity Hat",13,15,1,1],["Infinity Top",24,24,2,2],["Infinity Bottoms",20,20,1,3],
                         ["Magic Shortbow (imbued)",0,50,30,0],["Archer Helm",18,20,0,1],["Black Dragonhide Body",32,32,1,2],["Black Dragonhide Chaps",28,28,0,3]]

DROP_TABLES_FOOD = [["Tuna",10],["Lobster",12],["Swordfish",14],["Monkfish",16],["Shark",20],["Manta Ray",22],["Marlin",24]]

#UNIQUE TIER
LEGENDARY_GEAR = [["Crimson Kisten",0,60,50,0],["Inquisitor's Great Helm",30,5,5,1],["Inquisitor's Hauberk",45,10,7,2],["Inquisitor's Plateskirt",40,7,6,3],
                 ["Zorya's Tome",0,40,55,0],["Ancestral Hat",17,18,4,1],["Ancestral Robe Top",30,30,6,2],["Ancestral Robe Bottom",25,25,5,3],
                 ["Bow of Faerdhinen",0,75,45,0],["Crystal Helm",25,25,3,1],["Crystal Body",40,40,5,2],["Crystal Legs",33,33,4,3]]

def startingMenu():
    print("""<===]-- RuneScape Dungeons --[===>
1. New Game
2. Load Game
3. Exit""")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice > 0 and choice < 4:
                if choice == 1:
                    name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead = newGame()
                    return name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead
                elif choice == 2:
                    try:
                        name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead = loadGame()
                    except TypeError:
                        continue
                    return name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead
                elif choice == 3:
                    print()
                    print("See you next time!")
                    sys.exit()              
            else:
                print("Invalid choice, please pick from 1-3.")
        except ValueError:
            print("Invalid input, try again.")

def loadGame():
    try:
        with open("dungeon_save.dat","rb") as file:
            name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead = pickle.load(file)
            print()
            print(f"Game loaded. Welcome back, {name}.")
            print()
            return name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead
    except FileNotFoundError:
        print("No save file found.")
    except OSError:
        print("Save file found but cannot be read.")
    except Exception as e:
        print("An unexpected error occurred, please forward the developer the following information:")
        print(type(e),e)

def saveGame(gameStatus):
    try:  
        with open("dungeon_save.dat","wb") as file:
            pickle.dump(gameStatus,file)
        print("Game saved to dungeon_save.dat")
    except OSError:
        print("Unable to save to dungeon_save.dat")
    except Exception as e:
        print("An unexpected error occurred, please forward the developer the following information:")
        print(type(e),e)

def newGame():
    print("\n<===]-- RuneScape Dungeons --[===>")
    while True:
        try:
            name = input("Enter username: ")
            break
        except ValueError:
            print("Invalid input, try again.")
    health = 99
    gold = 0
    victories = 0
    inventory = []
    global BOSS_FIGHT,PHOENIX_NECK
    BOSS_FIGHT = PHOENIX_NECK = messageRead = False
    # Gear format -> [NAME,DEF,ACC(ADDITIVE),DMG(ADDITIVE),SLOT]
    # Gear list of lists format -> [[WEAPON],[HAT],[CHEST],[LEGS]]
    print("""Choose a class:
1. Warrior
2. Ranger
3. Mage
4. DEV CHEAT""")
    while True:
        try:
            characterClass = int(input("Enter your choice: "))
            if characterClass > 0 and characterClass < 5:
                break
            else:
                print("Invalid choice, please pick from 1-4.")
        except ValueError:
            print("Invalid input, try again.")
    if characterClass == 1: # Warrior
        gear = [["Steel Scimitar",0,20,10,0],
                ["Steel Full Helm",10,0,0,1],
                ["Steel Platebody",20,0,0,2],
                ["Steel Platelegs",18,0,0,3]]
        className = "Warrior"
    elif characterClass == 2: # Ranger
        gear = [["Willow Shortbow",0,12,8,0],
                ["Snakeskin Coif",6,6,0,1],
                ["Snakeskin Body",15,12,0,2],
                ["Snakeskin Chaps",8,6,0,3]]
        className = "Ranger"
    elif characterClass == 3: # Mage
        gear = [["Staff of Fire",0,10,12,0],
                ["Xerician Hat",3,5,0,1],
                ["Xerician Top",8,8,0,2],
                ["Xerician Robe",5,5,0,3]]
        className = "Mage"
    elif characterClass == 4: # Dev Cheat
        gear = [["Scythe of Vitur",0,1000,1000,0],
                ["Torva Full Helm",1000,100,100,1],
                ["Torva Platebody",1000,100,100,2],
                ["Torva Platelegs",1000,100,100,3]]
        className = "Dev"
    print()
    return name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead
        
def getStats(gear):
    totalDef = totalAcc = maxDmg = 0
    for i in range(len(gear)):
        totalDef += gear[i][1]
        totalAcc += gear[i][2]
        maxDmg += gear[i][3]
    gearStats = [totalDef,totalAcc,maxDmg]
    return gearStats

def getEncounter():
    if BOSS_FIGHT == True:
        return "monster"
    fate = rand.randint(1,1000)
    # Encounters - Monsters (50%) Treasure (20%) Supplies[Food] (20%) Empty Room (10%)
    if fate < 500:
        return "monster"
    elif fate < 700:
        return "treasure"
    elif fate < 900:
        return "supplies"
    elif fate <= 1000:
        return "empty"

def getTreasure():
    gold = rand.randint(5,50)
    #Treasure is all enemy drops PLUS unique gear - A gamble from worst to best
    luck = rand.randint(1,4)
    if luck == 1:
        itemIndex = rand.randint(0,len(DROP_TABLES_GEAR_WEAK)-1)
        item = DROP_TABLES_GEAR_WEAK[itemIndex]
    elif luck == 2:
        itemIndex = rand.randint(0,len(DROP_TABLES_GEAR_MEDIUM)-1)
        item = DROP_TABLES_GEAR_MEDIUM[itemIndex]
    elif luck == 3:
        itemIndex = rand.randint(0,len(DROP_TABLES_GEAR_STRONG)-1)
        item = DROP_TABLES_GEAR_STRONG[itemIndex]
    elif luck == 4:
        itemIndex = rand.randint(0,len(LEGENDARY_GEAR)-1)
        item = LEGENDARY_GEAR[itemIndex]
    print(f"You find a Treasure Chest which contains:")
    print(f"{gold} Gold, and a(n) {item[0]}!")
    drop = [False,item,gold]
    return drop

def getSupplies():
    foodIndex = rand.randint(0,len(DROP_TABLES_FOOD)-1)
    food = DROP_TABLES_FOOD[foodIndex]
    print(f"You find a barrel with some leftover supplies.")
    print(f"Looking inside, you find a(n) {food[0]}!")
    print(f"You pocket the food and continue onwards.")
    print()
    drop = [food,False,False]
    return drop

def getMonster(victories):
    # Monster sets are based on victories - more victories = stronger enemies
    # This is because more victories = better gear = stronger player
    if victories < 3: #Weak set
        return rand.choice(WEAK_SET)
    elif victories < 6: #Medium set
        return rand.choice(MEDIUM_SET)
    elif victories < MAX_VICTORIES-1: #Strong set, space for more sets
        return rand.choice(STRONG_SET)
    elif victories < MAX_VICTORIES:
        return rand.choice(BOSS_SET)

def monsterDrop(monster):
    lootRoll = rand.randint(0,11)
    for enemy in WEAK_SET:
        if monster[0] in enemy:
            foodRoll = rand.randint(0,2)
            lootGet = DROP_TABLES_GEAR_WEAK[lootRoll]
            goldRoll = rand.randint(8,20)
    for enemy in MEDIUM_SET:
        if monster[0] in enemy:
            foodRoll = rand.randint(2,4)
            lootGet = DROP_TABLES_GEAR_MEDIUM[lootRoll]
            goldRoll = rand.randint(15,28)
    for enemy in STRONG_SET:
        if monster[0] in enemy:
            foodRoll = rand.randint(4,6)
            lootGet = DROP_TABLES_GEAR_STRONG[lootRoll]
            goldRoll = rand.randint(22,39)

    foodGet = DROP_TABLES_FOOD[foodRoll]
    return [foodGet,lootGet,goldRoll]

def getFleeSuccess(flee):
    runChance = rand.randint(1,2)
    if runChance == 1:
        print("You successfully scurry away, nearly tripping in your haste to escape.")
        print()
        return True
    elif runChance == 2:
        print("You fail to get away. Combat continues.")
        print()
        return False

def monsterCombatRoll(monster,health,gearStats,gold,victories):
    if monster[3] > gearStats[0]:
        hitChance = 1 - (gearStats[0] + 2)/(2 * (monster[3] + 1))
    else:
        hitChance = monster[3] / (2 * (gearStats[0] + 1))
    hitRoll = rand.random()
    damageRoll = rand.randint(1,monster[4])
    if hitRoll < hitChance:
        health -= damageRoll
        print(f"The {monster[0]} hits you for {damageRoll} damage!")
    else:
        print(f"The {monster[0]} misses you!")
    return monster,health

def playerCombatRoll(monster,health,gearStats,gold,victories):
    if gearStats[1] > monster[2]:
        hitChance = 1 - (monster[2] + 2)/(2 * (gearStats[1] + 1))
    else:
        hitChance = gearStats[1] / (2 * (monster[2] + 1))
    hitRoll = rand.random()
    damageRoll = rand.randint(1,gearStats[2])
    if hitRoll < hitChance:
        monster[1] -= damageRoll
        print(f"You hit the {monster[0]} for {damageRoll} damage!")
    else:
        print(f"You missed the {monster[0]}!")
    return monster,health

def combatRoll(monster,health,gearStats,gold,victories,fleeAttempt):
    global PHOENIX_NECK
    flee = False
    if BOSS_FIGHT == True and fleeAttempt == True:
        print("You cannot run from a boss fight!")
        print()
        monster,health = monsterCombatRoll(monster,health,gearStats,gold,victories)
    elif fleeAttempt == True:
        if getFleeSuccess(flee) == True:
            flee = True
            return monster,health,flee
        else:
            monster,health = monsterCombatRoll(monster,health,gearStats,gold,victories)
    else:
        monster,health = playerCombatRoll(monster,health,gearStats,gold,victories)
        monster,health = monsterCombatRoll(monster,health,gearStats,gold,victories)

    if health <= 0 and PHOENIX_NECK == False:
        win = False
        print()
        print("Oh no, you are dead!")
        gameOver(win,health,gold,victories)
    elif health <= 0 and PHOENIX_NECK == True:
        print("The necklace the wizard gave you shatters, revitalizing you! (Set to 29 HP)")
        health = 29
        PHOENIX_NECK = False
    return monster,health,flee

def gameOver(win,health,gold,victories):
    if win == False:
        print("""
======= GAME OVER =======""")
        print("""You are dead, dead, dead
You are dead, dead, dead
Thought you were hot, guess what - you're not
You brought your whole adventure to a screeching halt
You are so~ so~ de~ad.
""")
        print(f"""======= FINAL STATS =======
Rooms Explored: {victories}
Total Gold: {gold}
Game Over!
""")
    if win == True:
        print(f"""
======= YOU ESCAPED =======
Congratulations!
You escaped the dungeon!
======= FINAL STATS =======
Rooms Explored: {victories}
Remaining Health: {health}
Total Gold: {gold}
""")
    main()

def equipNewGear(gear,drop):
    print()
    print(f"Stats for {drop[1][0]}: DEF[{drop[1][1]}] ACC[{drop[1][2]}] DMG[{drop[1][3]}]")
    print(f"Comparison to your current gear: DEF[+{drop[1][1]-gear[drop[1][4]][1]}] ACC[+{drop[1][2]-gear[drop[1][4]][2]}] DMG[+{drop[1][3]-gear[drop[1][4]][3]}]")
    while True:
        try:
            equipChoice = input("Would you like to equip the new item? (y/n): ").lower()
            if equipChoice == "y":
                print(f"You discard your {gear[drop[1][4]][0]} and equip the {drop[1][0]}.")
                print()
                gear[drop[1][4]] =  drop[1]
                break
            elif equipChoice == "n":
                print(f"You discard a(n) {drop[1][0]}")
                print()
                break
            else:
                print("Invalid choice, please select y or n.")
        except ValueError:
            print("Invalid input, try again.")

def combat(monster,health,gearStats,gear,gold,victories,win):
    print(f"You encounter a(n) {monster[0]}!")
    while True:
        print(f"Your Health: {health}")
        print(f"{monster[0]} Health: {monster[1]}")
        print("1. Attack")
        print("2. Run Away")
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if choice > 0 and choice < 3:
                    break
                else:
                    print("Invalid option, please select from 1-2")
            except ValueError:
                print("Invalid input, please try again.")
        print()
        fleeAttempt = False
        if choice == 1:
            monster,health,flee = combatRoll(monster,health,gearStats,gold,victories,fleeAttempt)
            if monster[1] <= 0 and BOSS_FIGHT == False:
                print()
                print(f"You killed the {monster[0]}!")
                drop = monsterDrop(monster)#FOOD,LOOT,GOLD
                print(f"The monster dropped {drop[2]} gold, and a(n) {drop[0][0]}. You pocket both.")
                print(f"The monster also dropped some equipment: {drop[1][0]}.")
                return health,drop,win
            elif monster[1] <= 0 and BOSS_FIGHT == True:
                print()
                print(f"You defeated the final boss, {monster[0]}!")
                drop = [False,False,100]
                print(f"{monster[0]} dropped {drop[2]} gold, which you pocket.")
                win = True
                return health,drop,win
        elif choice == 2:
            fleeAttempt = True
            monster,health,flee = combatRoll(monster,health,gearStats,gold,victories,fleeAttempt)
            if flee == True:
                drop = [False,False,0]
                return health,drop,win
  
def explore(health,gold,victories,inventory,gear,gearStats,win):
    encounter = getEncounter()
    if encounter == "monster":
        baseMonster = getMonster(victories)
        monster = baseMonster[:]
        health,drop,win = combat(monster,health,gearStats,gear,gold,victories,win)
    elif encounter == "treasure":
        drop = getTreasure()
    elif encounter == "supplies":
        drop = getSupplies()
    elif encounter == "empty":
        print("""You enter the room and see a sign. It reads:
'This place is not a place of honour.
Nothing valued is here.'
Unsettled, and bereft of gain, you forge onwards.
""")
        drop = [False,False,0]
    return health,drop,win

def main():
    global PHOENIX_NECK, BOSS_FIGHT
    name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead = startingMenu()
    
    win = False

    while True:
        print(f"""<===]-- RuneScape Dungeons --[===>
Player: {name}
Class: {className}
Health: {health}
Gold: {gold}
Victories: {victories} / {MAX_VICTORIES}""")
        if PHOENIX_NECK == True:
            print(f"Phoenix Necklace is Equipped")
        print(f"""
1. Explore Next Room
2. View Inventory / Heal
3. View Gear
4. Save Game
5. Quit Game
""")

        gearStats = getStats(gear) #DEF,ACC,DMG
        if victories == MAX_VICTORIES-1:
            BOSS_FIGHT = True
            if messageRead == False:
                print(f"""A wizard appears in front of you!
'Salutations, {name}!
The next room contains a challenge far greater than any you've faced thus far.
Here, this is my gift to you.'
The wizard hands you a golden necklace embedded with a shimmering diamond, which you equip.
The wizard continues: 'That necklace will save your life, but only once.
Prepare thyself, and may fate shine upon you.'
The wizard disappears in a puff of smoke.
Emboldened, you continue onwards.""")
                messageRead = PHOENIX_NECK = True
        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if choice > 0 and choice < 6:
                    break
                else:
                    print("Invalid option, please select between 1-5.")
            except ValueError:
                print("Invalid input, try again.")
        print()

        if choice == 1: #Explore
            health,drop,win = explore(health,gold,victories,inventory,gear,gearStats,win)

            if drop[0] != False:
                inventory.append(drop[0])
            if drop[1] != False:
                equipNewGear(gear,drop)
            if drop[2] != False:
                gold += drop[2]
                
            victories += 1
            if BOSS_FIGHT == True and win == True:
                gameOver(win,health,gold,victories)
            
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
                            healChoice = input("Would you like to heal? (y/n): ").lower()
                            if healChoice == "y" or healChoice == "n":
                                break
                            else:
                                print("Invalid choice, please select y or n.")
                        except ValueError:
                            print("Invalid input, try again.")            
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
                                    print("Exiting inventory.")
                                    break
                                elif health >= 99:
                                    print("You are already full health, exiting inventory.")
                                    break
                                else:
                                    print(f"Invalid choice, please select between 1-{len(inventory)}")
                            except ValueError:
                                print("Invalid input, try again.")
            
            print()
        elif choice == 3: #Gear
            print(f"""You are wielding a(n) {gear[0][0]}.
Your head is protected by a(n) {gear[1][0]}.
Your chest is protected by a(n) {gear[2][0]}.
Your legs are protected by a(n) {gear[3][0]}.
Gear Stats: Defence[{gearStats[0]}] Accuracy[{gearStats[1]}] Damage[{gearStats[2]} Max]
""")
        
        elif choice == 4: #Save
            gameStatus = [name,health,gold,victories,inventory,gear,className,PHOENIX_NECK,BOSS_FIGHT,messageRead]
            saveGame(gameStatus)
            print()

        elif choice == 5: #Quit
            print("Thanks for playing! See you next time.")
            sys.exit()

if __name__ == "__main__":
    main()
