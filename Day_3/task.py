# ---IF ELSE---
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster!")
else :
    print("Sorry, you have to grow taller before you can ride")

# Modulo
# PAUSE 1
print("The answer of module 10 % 3 is:", (10 % 3))

# PAUSE 2
checkOddEven = int(input("Enter the number: "))
if checkOddEven % 2 == 0:
    print("Even")
else:
    print("Odd")



# --- MODULO---
# PAUSE 1
print("The answer of module 10 % 3 is:", (10 % 3))

# PAUSE 2
checkOddEven = int(input("Enter the number: "))
if checkOddEven % 2 == 0:
    print("Even")
else:
    print("Odd")


# ---NESTING AND ELIF---
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age == 0:
        print("You are not born")
    elif age <=12:
        print("Please pay $5.")
    elif age <= 18:
        print("Please pay $7.")
    else:
        print("Please pay $12.")
else:
    print("Sorry you have to grow taller before you can ride.")


# ---MULTIPLE IFS---
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Child ticket pay $5.")
    elif age <= 18:
        bill = 7
        print("Youth ticket pay $7.")
    else:
        bill = 12
        print("Adult ticket pay $12.")

    wantsPhoto = input("Do you want to have a photo? Type y for Yes and n for No. ")
    if wantsPhoto == "y":
        bill += 3

    print(f"Your final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")


# ---PYTHON PIZZA---
finalBill = 0
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
if size == "S":
    finalBill = 15
elif size == "M":
    finalBill = 20
elif size == "L":
    finalBill = 25
else:
    print("You typed the wrong inputs.")

pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
if pepperoni == "Y":
    if size == "S":
        finalBill += 2
    else:
        finalBill += 3

extra_cheese = input("Do you want extra cheese? Y or N: ")
if extra_cheese == "Y":
    finalBill += 1

print(f"Your final bill is: ${finalBill}.")

# Small / medium and large - 15, 20, 25
# Peporine small / medium Large - 2, 3
# Extra chesse - 1


# ---LOGICAL OPERATORS---
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("Child tickets are $5.")
    elif age <= 18:
        bill = 7
        print("Youth tickets are $7.")
    else:
        bill = 12
        print("Adult tickets are $12.")
        if age >= 45 and age <= 55:
            bill = 0

    wants_photo = input("Do you want a photo taken? Y or N. ")
    if wants_photo == "Y":
        bill += 3

    print(f"Your final bill is ${bill}")

else:
    print("Sorry, you have to grow taller before you can ride.")


# ---TREASURE ISLAND PROJECT---
print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("You are at a cross road. Where you want to go?")
firstCrossRoad = input("         Type Left or Right        \n").lower()
if firstCrossRoad == "Left" or firstCrossRoad == "left":
    print("Great job. You survived.")
    secondCrossRoad = input("Now you reached a river. Swim or wait?")
    if secondCrossRoad == "wait" or secondCrossRoad == "Wait":
        print("Awesome!! You survived again.")
        thirdCrossRoad = input("This is a dead end. Choose anyone door..")
        if thirdCrossRoad == "Yellow" or thirdCrossRoad == "yellow":
            print("Alash!! You Win. Winner Winner Chicken Dinner XD")
        elif thirdCrossRoad == "blue" or thirdCrossRoad == "Blue":
            print("Noooo... You are eaten by beasts. GAME OVER :<(")
        elif thirdCrossRoad == "red" or thirdCrossRoad == "Red":
            print("wth!! You are burning on fire.. GAME OVER :<(")
        else:
            print("No No Noooo. GAME OVER ;(")
    else:
        print("Ahh!! Attacked by trout. GAME OVER :/")
else:
    print("You fell into a hole. GAME OVER :(")
