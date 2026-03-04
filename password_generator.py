import random
import string

print("Password Generator")

length = int(input("Enter password length: "))

use_letters = input("Include letters? (y/n): ")
use_numbers = input("Include numbers? (y/n): ")
use_symbols = input("Include symbols? (y/n): ")

characters = ""

if use_letters == 'y':
    characters += string.ascii_letters

if use_numbers == 'y':
    characters += string.digits

if use_symbols == 'y':
    characters += string.punctuation

password = ''.join(random.choice(characters) for _ in range(length))

print("Generated Password:", password)
def check_strength(password):
    strength = 0

    if any(char.islower() for char in password):
        strength += 1

    if any(char.isupper() for char in password):
        strength += 1

    if any(char.isdigit() for char in password):
        strength += 1

    if any(char in string.punctuation for char in password):
        strength += 1

    if strength <= 2:
        return "Weak"
    elif strength == 3:
        return "Medium"
    else:
        return "Strong"
    
strength = check_strength(password)
print("Password Strength:", strength)