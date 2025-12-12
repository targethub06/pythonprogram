import random

letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
symbols = "!@#$%&*?"

all_chars = letters + letters.upper() + numbers + symbols

password = ""
for i in range(10):     # password length = 10
    password += random.choice(all_chars)
print(password)
