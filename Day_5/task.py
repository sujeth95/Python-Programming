# --- For Loops ---
fruits = ["Apple", "Peach", "Pear"]
for fruit in fruits:
    # print(fruit)
    print(fruit + " pie")

print(fruits)

# --- Highest Score ---
student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
# # Summing using function
# total_exam_score = sum(student_scores)
# print(total_exam_score)
#
# # Summing using for loop
# sum = 0
# for score in student_scores:
#     sum += score
# print(sum)

# Finding max number using function
max_exam_score = max(student_scores)
print(max_exam_score)

# Finding max number using for loop, conditional statements etc....
num = 0
for score in student_scores:
    if score > num:
        num = score

print(num)


# --- For Loops with Range ---
# Range function
# This function is used as a conjunction with another function

# for number in range(1, 11):
#     print(number)

# Step up with 3 numbers
# for number in range(1, 11, 3):
#     print(number)

# Gauss Challenge
# total = 0
# for number in range(1, 101):
#     total += number

# print(total)



# FizzBuzz challenge
for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)


# --- Password Generator ---
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# Easy....
# final_password = ""
# # Pick random letters
# for i in range(nr_letters):
#     final_password += random.choice(letters)
#
# # Pick random symbols
# for i in range(nr_symbols):
#     final_password += random.choice(symbols)
#
# # Pick random numbers
# for i in range(nr_numbers):
#     final_password += random.choice(numbers)
#
# print(final_password)

# Hard
final_password_list = []
# Pick random letters
for i in range(nr_letters):
    final_password_list += random.choice(letters)

for i in range(nr_symbols):
    final_password_list.append(random.choice(symbols))

for i in range(nr_numbers):
    final_password_list += random.choice(numbers)

random.shuffle(final_password_list)
# print("".join(final_password_list))  # Can also use this instead of for loop to convert into string.
final_password = ''
for char in final_password_list:
    final_password += char
print(f"Your password is: ${final_password}")