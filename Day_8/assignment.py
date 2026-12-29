# --- LIFE IN WEEKS ---
# total_life = 52 * 90

# def life_in_weeks(currentAge):
#     life_lived = 52 * currentAge
#     life_remaining = total_life - life_lived
    
#     return life_remaining
    
# age = int(input("What is your age? "))
# print(f"You have {life_in_weeks(age)} weeks left.")


# --- LOVE CALCULATOR ---
def calculate_love_score(name1, name2):
    trueCounter = 0;
    loveCounter = 0;
    full_Name = name1.lower() + name2.lower()

    for name in full_Name:
        # True
        if name == 't':
            trueCounter += 1
        if name == 'r':
            trueCounter += 1
        if name == 'u':
            trueCounter += 1
        if name == 'e':
            trueCounter += 1
        # Love
        if name == 'l':
            loveCounter += 1
        if name == 'o':
            loveCounter += 1
        if name == 'v':
            loveCounter += 1
        if name == 'e':
            loveCounter += 1

    print(f"Love Score: {trueCounter}{loveCounter}")


# calculate_love_score("Kanye West", "Kim Kardashian")
inputName1 = input("Enter your name: ")
inputName2 = input("Enter your crush name: ")
calculate_love_score(inputName1, inputName2)

