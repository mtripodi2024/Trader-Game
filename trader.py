# https://www.w3schools.com/python/ref_random_randint.asp
import random
# https://en.wikipedia.org/wiki/Sigmoid_function
import math
# https://www.geeksforgeeks.org/pygame-tutorial/
# import pygame

# pygame.init()
# screen = pygame.display.set_mode((400, 300))

day = 1
DAY_MAX = 14
hour = 1
inventory_count = 0
trades = 0

class Good():
    def __init__(self, name: str, mean: int, value: int):
        self.NAME = name
        self.mean = mean
        self.stock = 0
        self.VALUE = value
    
    # Verifies if a good is in stock right now (for display, maybe)
    def in_stock(self) -> bool:
        return self.stock != 0
    
    # Gets a random number of the good, probably close to the defined average
    def distribute(self) -> int:
        return randint(0, self.mean) + randint(0, self.mean)
    
class Level():
    def __init__(self, lev_num: int, hours: int, goods: int, inventory_max: int, means: list[int]):
        self.HOURS = hours
        self.GOODS = goods
        self.INVENTORY_MAX = inventory_max
        self.MEANS = means
        self.LEVEL = lev_num

    def update_means(self):
        for i in range(0, self.goods):
            inventory[i].mean = self.MEANS[i]
    
LEVELS: list[Level] = [
    Level(0, 1, 2, 10, [3, 2]),
    Level(1, 2, 2, 20, [3, 2]),
    Level(2, 3, 3, 30, [4, 2, 1])
]

level = LEVELS[0]  


# https://www.w3schools.com/python/python_dictionaries.asp
inventory: list[Good] = [
    Good("Sticks", 3, 2),
    Good("Pebbles", 2, 3),
    Good("Seeds", 1, 5)
]

# https://realpython.com/python-type-checking/

# Shortening the name
def randint(min: int, max: int) -> int:
    return random.randint(min, max)

def level_up():
    global level
    level = LEVELS[level.LEVEL+1]
    print("You levelled up!")

# Simulates collecting goods in the wilderness
def collect():

    global inventory_count, inventory, level

    # Collects some sticks and pebbles (around 3 sticks and 2 pebbles)
    collection = [inventory[0].distribute(), inventory[1].distribute()]

    # Updates the inventory
    inventory[0].stock += collection[0]
    inventory[1].stock += collection[1]
    inventory_count += collection[0] + collection[1]
    
    # Displays the update
    print("// Found " + str(collection[0]) + " sticks")
    print("// Found " + str(collection[1]) + " pebbles")

    # Determines if the collection made the person exceed the inventory
    # Drops some sticks to get back to a full inventory if needed
    i = 0
    while inventory_count > level.INVENTORY_MAX:
        inventory_count-= 1
        inventory[0].stock-= 1
        i+= 1
    if i != 0:
        print("// Dropped " + str(i) + " sticks")
    
# Displays the  current game stats to the user
def display():
    print("*"*30)
    print("Level: " + str(level.LEVEL))
    print("Day: " + str(day) + " / " + str(DAY_MAX))
    print("Hour: " + str(hour) + " / " + str(level.HOURS))
    for i in range(0,level.GOODS):
        # https://www.w3schools.com/python/ref_string_capitalize.asp
        print(inventory[i].NAME + ": " + str(inventory[i].stock))
    print("Total: " + str(inventory_count) + " / " + str(level.INVENTORY_MAX))
    print("*"*30)
    print()


# Simulates trading goods
def trade():
    global inventory_count, level

    # Helper function for who benefits from the trade
    # (0,0.5) for the player, (0.5,1) for the customer, 0.5 for balanced
    def trade_value() -> float:
        # Positive for benefiting player, 
        value_diff =  receipt.VALUE * num_receiving - give.VALUE * num_giving
        return 1 / (1 + math.pow(math.e, value_diff))
    
    # Determines whether or not a customer will accept a trade
    def convincing():
        if trade_value() > random.random():
            process_trade()
        else:
            print("The customer declines the offer.")

    # Helper function to update the inventory (if the trade would not exceed capacity)
    def process_trade():
        global inventory_count
        if inventory_count + num_receiving - num_giving > level.INVENTORY_MAX:
            print("// Not enough inventory space")
        elif give.stock < num_giving:
            print("Not enough " + give.NAME)
        else:
            print("// Accepted")
            receipt.stock+= num_receiving
            give.stock-= num_giving
            inventory_count+= num_receiving - num_giving

            if level.LEVEL == 1:
                level_up()
    
    # Decides how much power the user will have in the trade
    custumization = randint(0,3)
    if level.LEVEL == 1:
        custumization = 0

    # Determines what goods are being traded for and with
    receipt = inventory[randint(0, level.GOODS-1)]
    give = inventory[randint(0, level.GOODS-1)]
    while give == receipt:
        give = inventory[randint(0, level.GOODS-1)]
    

    num_receiving = 0
    num_giving = 0

    if custumization == 0:
        # Option where the computer makes a full trade offer
        num_receiving = receipt.distribute() + 1
        num_giving = give.distribute() + 1
        print("\" I have " + str(num_receiving) + " " + receipt.NAME.lower())
        print("I want " + str(num_giving) + " " + give.NAME.lower())
        response = input("Do you accept? \"")

        if response == "Y":
            process_trade()
        else:
            print("You decline")

    elif custumization == 1:
        # Option where the customer is trying to sell a certain amount
        num_receiving = receipt.distribute() + 1
        print("\" I have " + str(num_receiving) + " " + receipt.NAME.lower())
        num_giving = int(input("How many " + give.NAME.lower() + " can I get for that? \""))


        convincing()

    elif custumization == 2:
        # Option where the customer is trying to buy a certain amount
        num_giving = give.distribute() + 1
        print("\" I want " + str(num_giving) + " " + give.NAME.lower())
        num_receiving = int(input("How many " + receipt.NAME.lower() + " do I need for that? \""))
        convincing()

    elif custumization == 3:
        # Option where the user gets to make their own deal
        print("\" I want " + give.NAME.lower() + " in exchange for " + receipt.NAME.lower())
        print("What deal can you give me? \"")
        num_receiving = int(input(receipt.NAME + " (receving): "))
        num_giving = int(input(give.NAME + "(giving): "))
        convincing()

    

    


# Loops through each hour, displaying the game stats
def game_loop():
    global hour, day, DAY_MAX, level
    display()
    newInput = input("")
    while newInput != "X":

        if newInput == "E":
            if inventory_count != level.INVENTORY_MAX:
                collect()
            else:
                print("You are at capacity already")

            if level.LEVEL == 0:
                level_up()

        elif newInput == "T" and level.LEVEL > 0:
            trade()
        else:
            print("Wasted hour")
        
        if hour == level.HOURS:
            hour = 1
            day+= 1
            if day > DAY_MAX:
                print("Completed")
                break
        else:
            hour+= 1

        
        display()
        newInput = input("")

    
    display()

game_loop()

# pygame.quit()
