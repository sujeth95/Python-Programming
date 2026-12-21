# --- Random Module ---
import random  # random have all the required code to generate random numbers.

# import my_module
#
random_integer =  random.randint(1, 10)
print(random_integer)

# print(my_module.my_favourite_number)

# Random number generator... (Recommended to use)
random_number_0_to_1 = random.random() * 10
print(random_number_0_to_1)

# Random float number generator...
random_float = random.uniform(1,10)
print(random_float)


# Print Heads or Tail
checkNumber = random.randint(0, 1)
if checkNumber == 0:
    print("Heads")
else:
    print("Tails")


# --- Lists ---

states_of_america = ["Delaware", "Pennsylvania",
                     "New Jersey", "Georgia",
                     "Connecticut", "Massachusetts",
                     "Maryland", "South Carolina",
                     "New Hampshire", "Virginia",
                     "New York", "North Carolina",
                     "Rhode Island", "Vermont",
                     "Kentucky", "Tennessee",
                     "Ohio", "Louisiana", "Indiana",
                     "Mississippi", "Illinois",
                     "Alabama", "Maine", "Missouri",
                     "Arkansas", "Michigan", "Florida",
                     "Texas", "Iowa", "Wisconsin",
                     "California", "Minnesota", "Oregon",
                     "Kansas", "West Virginia", "Nevada",
                     "Nebraska", "Colorado", "North Dakota",
                     "South Dakota", "Montana", "Washington",
                     "Idaho", "Wyoming", "Utah", "Oklahoma",
                     "New Mexico", "Arizona", "Alaska", "Hawaii"]

# print(states_of_america[0])
states_of_america[0] = "New Delaware"
print(states_of_america[0])


# --- Banker Roulette ---
import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

# 1st option
nameCount = random.randint(0, len(friends)-1)
print(f"{friends[nameCount]} has to pay the bill.")

# 2nd Option
print(random.choice(friends))


# --- Index Error ---
states_of_america = ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut", "Massachusetts", "Maryland",
                     "South Carolina", "New Hampshire", "Virginia", "New York", "North Carolina", "Rhode Island",
                     "Vermont", "Kentucky", "Tennessee", "Ohio", "Louisiana", "Indiana", "Mississippi", "Illinois",
                     "Alabama", "Maine", "Missouri", "Arkansas", "Michigan", "Florida", "Texas", "Iowa", "Wisconsin",
                     "California", "Minnesota", "Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska", "Colorado",
                     "North Dakota", "South Dakota", "Montana", "Washington", "Idaho", "Wyoming", "Utah", "Oklahoma",
                     "New Mexico", "Arizona", "Alaska", "Hawaii"]

print(states_of_america)
