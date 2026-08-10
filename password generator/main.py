import random
import string

print("=" * 40)
print("      PASSWORD GENERATOR")
print("=" * 40)

characters = string.ascii_letters + string.digits + string.punctuation

try:
    length = int(input("Enter password length: "))

    if length <= 0:
        print("Password length must be greater than zero.")
    else:
        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("\nGenerated Password:")
        print(password)

except ValueError:
    print("Please enter a valid number.")