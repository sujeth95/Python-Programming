from art import logo

alphabet = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]
print(logo)
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.


# Task 1
def encrypt(original_text, shift_amount):
    final_position = ""
    for text in original_text:
        if text in alphabet:
            position_at = alphabet.index(text) + shift_amount
            final_position += alphabet[
                position_at % len(alphabet)
            ]  # Covering the case of z shifting for 9 using len(alphabet)
        else:
            final_position += text

    return final_position


# TODO-1: Create a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as inputs.
# TODO-2: Inside the 'decrypt()' function, shift each letter of the 'original_text' *backwards* in the alphabet
#  by the shift amount and print the decrypted text.
# TODO-3: Combine the 'encrypt()' and 'decrypt()' functions into one function called 'caesar()'.
#  Use the value of the user chosen 'direction' variable to determine which functionality to use.


def decrypt(original_text, shift_amount):
    final_position = ""
    for text in original_text:
        if text in alphabet:
            position_at = alphabet.index(text) - shift_amount
            final_position += alphabet[position_at % len(alphabet)]
        else:
            final_position += text

    return final_position


# TODO-1: Import and print the logo from art.py when the program starts.
# TODO-2: What happens if the user enters a number/symbol/space?
# TODO-3: Can you figure out a way to restart the cipher program?

restart = False


def ceasar(name, text, shift):
    if name == "decode":
       return print(f"Decrypted: {decrypt(text, shift)}")
    elif name == "encode":
       return print(f"Encrypted: {encrypt(text, shift)}")
    else:
       return print("You have entered invalid input")

ceasar(direction, text, shift)


while restart != True:
    ans = input("Would you like to restart. Type 'yes' and 'no' to cancel \n").lower()
    if ans == 'yes':
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
        text = input("Type your message:\n").lower()
        shift = int(input("Type the shift number:\n"))
        ceasar(direction, text, shift)
    else:
        print("Exiting...")
        restart = True