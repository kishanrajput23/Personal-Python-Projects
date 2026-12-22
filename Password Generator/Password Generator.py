import secrets
import string

print('Welcome to our Password Generator')
print('=================================')

chars = string.ascii_letters + string.digits + '!@#$%^&*?'


def read_number(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value <= 0:
            print("Please enter a number greater than zero.")
            continue
        return value


number = read_number('Amount of Password generate: ')

length = read_number('Enter the length of Password Generate: ')

print('\nhere is your Password')
for pwd in range(number):
    # secrets is designed for passwords; random is predictable and should not be used for them
    Passwords = ''.join(secrets.choice(chars) for c in range(length))
    print(Passwords)
