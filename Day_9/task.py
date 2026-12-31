# --- Dictionary ---

programming_dictionary = {
    "Bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again.",
    "Loop": "This action of doing something over and over again",
}

# print(programming_dictionary["Bug"])

# programming_dictionary["Task"] = "The task is to be completed."
# print(programming_dictionary["Task"])
#
# # creating empty dictionary
# emtpy_dictionary = {}
#
# # Wipe an existing dictionary
# programming_dictionary = {}
# print(programming_dictionary)

# # Edit an item in a dictionary
# programming_dictionary["Bug"] = "There is no error"
# print(programming_dictionary["Bug"])

# Loop through a dictionary
# NOTE: Only gives you the key of the dictionary
for key in programming_dictionary:
    print(key)
    # To get the key value of the dictionary
    print(programming_dictionary[key])


# --- Nested Lists and Dictionaries ---
capitals = {
    "France": "Paris",
    "Germany": "Berlin"
}

# # Nested List in Dictionary
# travel_log = {
#     "France": ["Paris", "Little", "Dijon"],
#     "Germany": ["Stuttgart", "Berlin"]
# }

# # Print Little
# print(travel_log["France"][1])
# print(travel_log["France"])

# # Print "D"
# nested_list = ["A", "B", ["C", "D"]]
# print(nested_list[2][1])

# Nested dictionary
travel_log = {
    "France": {
        "num_times_visited": 8,
        "cities_visited": ["Paris", "Lille", "Dijon"]
    },
    "Germany": {
        "cities_visited": ["Hamburg","Stuttgart", "Berlin"],
        "total_visits": 5
    },
}

print(travel_log["Germany"]["cities_visited"][1])