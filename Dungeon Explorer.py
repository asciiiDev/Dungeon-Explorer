#Project - Dungeon Explorer
import sys
import random as rand

MAX_VICTORIES = 10 # Current max room limit, not hardcoded
PHOENIX_NECK = False
BOSS_FIGHT = False

#Enemy list setup - [NAME,HP,DEF,ACC,DMG]
WEAK_SET = [["Monk of Zamorak",20,18,25,7],["Skeleton",22,20,24,5],["Hobgoblin",24,20,22,5],["Black Knight",25,22,25,5],["Flesh Crawler",18,10,40,5]]
MEDIUM_SET = [["Monk of Zamorak",25,25,25,7],["Skeleton",30,24,24,6],["Hobgoblin",29,24,22,5],["Black Knight",30,25,25,5],["Flesh Crawler",25,10,40,5]]
STRONG_SET = [["Monk of Zamorak",25,25,25,7],["Skeleton",30,24,24,6],["Hobgoblin",29,24,22,5],["Black Knight",30,25,25,5],["Flesh Crawler",25,10,40,5]]
BOSS_SET = [["Monk of Zamorak",25,25,25,7],["Skeleton",30,24,24,6],["Hobgoblin",29,24,22,5],["Black Knight",30,25,25,5],["Flesh Crawler",25,10,40,5]]
#MITH TIER
#GEAR - [NAME,DEF,ACC,DMG,SLOT] - WEP,HELM,BODY,LEG (0,1,2,3)
#ANY CLASS CAN WEAR ANY GEAR CURRENTLY - MAKES NO SENSE IN RS ACCURACY TERMS.
#MAKE ITEMS CLASS ONLY? -> LOWERS LOOT DIVERSITY -> INCREASES SENSE OF CLASS
#WILL DO IF I DONT RUN OUT OF TIME
DROP_TABLES_GEAR_WEAK = [["Mithril Scimitar",0,30,14,0],["Mithril Full Helm",15,0,0,1],["Mithril Platebody",30,0,0,2],["Mithril Platelegs",25,0,0,3],
                         ["Mystic Air Staff",0,15,16,0],["Mystic Hat",5,8,0,1],["Mystic Robe Top",12,12,1,2],["Mystic Robe Bottom",8,8,0,3],
                         ["Maple Longbow",0,18,12,0],["Robin Hood Hat",8,10,0,1],["Rangers' Tunic",18,16,0,2],["Rangers' Tights",12,12,0,3]]
#RUNE TIER
DROP_TABLES_GEAR_MEDIUM = [[]]
#DRAGON TIER
DROP_TABLES_GEAR_STRONG = [[]]
DROP_TABLES_FOOD = [["Tuna",10],["Lobster",12],["Swordfish",14],["Monkfish",16],["Shark",20],["Manta Ray",22],["Marlin",24]]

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
    # Gear format -> [NAME,DEF,ACC(ADDITIVE),DMG(ADDITIVE),SLOT]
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
        gear = [["Steel Scimitar",0,20,10,0],#["Iron Scimitar",0,10,5]
                ["Steel Full Helm",10,0,0,1],
                ["Steel Platebody",20,0,0,2],
                ["Steel Platelegs",18,0,0,3]] #CHANGE BASE QUAL TO STEEL?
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
    if BOSS_FIGHT == True:
        return "monster"
    fate = rand.randint(1,1000)
    #WILL SKIP DEAD ADVENTURER FOR NOW - NEED TO CUT BACK ON SCOPE - [Monsters (50%) Treasure (15%) Supplies[Food] (15%) Dead Adventurer (10%) Empty Room (9.9%) MegaRare (0.1%)]
    # Encounters - Monsters (50%) Treasure (20%) Supplies[Food] (20%) Empty Room (9.9%) MegaRare (0.1%)
    if fate < 0:
        return "monster"
        """
    elif fate < 700:
        return "treasure"
    elif fate < 900:
        return "supplies"
        """
    elif fate <= 1000:
        return "empty"
    #elif fate == 1000: #Jackpot!
        #return "jackpot"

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
            
    #if monster[0] in WEAK_SET:
            foodRoll = rand.randint(0,2)
            lootGet = DROP_TABLES_GEAR_WEAK[lootRoll]
            goldRoll = rand.randint(8,20)
    if monster[0] in MEDIUM_SET:
        foodRoll = rand.randint(2,4)
        lootGet = DROP_TABLES_GEAR_MEDIUM[lootRoll]
        goldRoll = rand.randint(15,28)
    if monster[0] in STRONG_SET:
        foodRoll = rand.randint(4,6)
        lootGet = DROP_TABLES_GEAR_STRONG[lootRoll]
        goldRoll = rand.randint(22,39)

    foodGet = DROP_TABLES_FOOD[foodRoll]
    return [foodGet,lootGet,goldRoll]

def combatRoll(monster,health,gearStats,gold,victories):
    global PHOENIX_NECK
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

    if health <= 0 and PHOENIX_NECK == False:
        win = False
        gameOver(win,health,gold,victories)
    elif health <= 0 and PHOENIX_NECK == True:
        print("The necklace the wizard gave you shatters, revitalizing you! (+29 HP)")
        health += 29
        PHOENIX_NECK = False
    return monster,health
        

def gameOver(win,health,gold,victories):
    if win == False:
        #print("You have died. Game Over.")
        print("""You are dead, dead, dead
You are dead, dead, dead
Thought you were hot, guess what you're not
You brought your whole adventure to a screeching halt
You are so~ so~ de~ad.""")
        #find a way to display stats
        print(f"""Rooms Explored: {victories}
Total Gold: {gold}
Game Over!""")
    if win == True:
        print(f"""Congratulations!
You escaped the dungeon!
Rooms Explored: {victories}
Remaining Health: {health}
Total Gold: {gold}
You Win!""")
    main()


def combat(monster,health,gearStats,gear,gold,victories,win):
    print(f"You encounter a(n) {monster[0]}!")
    while True:
        print(f"Your Health: {health}")
        print(f"{monster[0]} Health: {monster[1]}")
        print("1. Attack")
        print("2. Run Away")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            monster,health = combatRoll(monster,health,gearStats,gold,victories)
            if monster[1] <= 0 and BOSS_FIGHT == False:
                print(f"You killed the {monster[0]}!")
                drop = monsterDrop(monster)#FOOD,LOOT,GOLD
                print(f"The monster dropped {drop[2]} gold, and a(n) {drop[0][0]}. You pocket both.")
                print(f"The monster also dropped some equipment: {drop[1][0]}.")
                print(f"The equipment's stats are: DEF[{drop[1][1]}] ACC[{drop[1][2]}] DMG[{drop[1][3]}]")
                print(f"Comparison to your current gear: DEF[+{drop[1][1]-gear[drop[1][4]][1]}] ACC[+{drop[1][2]-gear[drop[1][4]][2]}] DMG[+{drop[1][3]-gear[drop[1][4]][3]}]")
                if (equipChoice := input("Would you like to equip the new item? (y/n): ")) == "y":
                    gear[drop[1][4]] =  drop[1]
                else:
                    print(f"You discard a(n) {drop[1][0]}")
                return health,drop,gear,win
            elif BOSS_FIGHT == True:
                drop = [False,False,100]
                win = True
                return health,drop,gear,win
        elif choice == 2:
            runChance = rand.randint(1,2)
            if runChance == 1:
                print("You flee from combat.")
                drop = [False,False,0]
                return health,drop
            elif runChance == 2:
                print("You fail to get away. Combat continues.")

  
def explore(health,gold,victories,inventory,gear,gearStats,win):
    encounter = getEncounter()
    if encounter == "monster":
        baseMonster = getMonster(victories)
        monster = baseMonster[:]
        health,drop,gear = combat(monster,health,gearStats,gear,gold,victories)
        return health,drop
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
        drop = [False,False,0]
        return health,drop
    elif encounter == "jackpot":
        jackpot = getMega()
        

def main():
    name,health,gold,victories,inventory,gear,className = startingMenu()
    win = False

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
            global PHOENIX_NECK,BOSS_FIGHT
            PHOENIX_NECK = BOSS_FIGHT = True
        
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
            health,drop = explore(health,gold,victories,inventory,gear,gearStats,win)
            #[foodGet,lootGet,goldRoll]
            print(drop)
            gold += drop[2]
            if drop[0] != False:
                inventory.append(drop[0])
                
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
