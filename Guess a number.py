import random

number = random.randint(1,10)

guesses = 0

while guesses < 3:
    guess_number = int(input("Enter a number between 1 and 10: "))
    guesses += 1

    if guess_number == number:
        print("You are right")
        break

    elif guesses == 3:
        print("Game over")

    else:
        print("You are not right")



