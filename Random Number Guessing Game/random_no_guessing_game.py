import random

num = random.randint(1, 100)

user_input = 0

count = 0

print("I'm thinking of a number between 1 and 100.")

while user_input != num:
    try:
        user_input = int(input("Enter your guess "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if user_input < num:
        print("Your number is too low")
        print("Try Again")

    elif user_input > num:
        print("Your number is too high")
        print("Try Again")

    else:
        print("Congratulations you guessed the right number")

    count += 1

print("Kudos to you!!")
print("You took", str(count), "trials for guessing the correct number")
