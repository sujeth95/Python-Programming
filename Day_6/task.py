print("Hello")
num_char = len("Hello")
print(num_char)


# Create a function
def my_function():
    return "Hello from inside my_function"


print(my_function())


# Reeborg's world game
# def turn_right():
#     turn_left()
#     move()
#     turn_around()
#     move()
#
# def turn_around():
#     turn_left()
#     turn_left()
#     turn_left()
#
# move()
# move()
# turn_right()

# Reeborg's world making a square
# def turn_right():
#     move()
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# def final_turn():
#     move()
#     turn_left()
#     turn_left()
#
#
# turn_left()
# turn_right()
# turn_right()
# turn_right()
# final_turn()

# Reeborg's world jump game
# def jump():
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
#
#
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# for i in range(0, 6):
#     move()
#     jump()

# --- While Loops ---

# Reeborg's world while loop
# def jump():
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()

# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()

# while not at_goal():
#     move()
#     jump()

# Random Hurdle challenge
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# def jump():
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
#
#
# while not at_goal():
#     if not front_is_clear():
#         jump()
#     else:
#         move()

# Reeborg's world Intermediate Problem (Can lead to infinite loop)
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# def jump():
#     turn_left()
#     if front_is_clear():
#         move()
#         if not wall_on_right():
#             turn_right()
#             if not at_goal():
#                 move()
#     else:
#         turn_left()
#
#
# while not at_goal():
#     if not wall_on_right() and not front_is_clear():
#         turn_right()
#         if front_is_clear():
#             move()
#         else:
#             jump()
#     elif not front_is_clear():
#         jump()
#     else:
#         move()
