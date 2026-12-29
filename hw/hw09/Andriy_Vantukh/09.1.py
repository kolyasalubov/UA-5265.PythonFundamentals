import random

random_number = random.randint(1,100)
attempts = 0

while True:
    user_choice = int(input("Choose a number (1-100): "))
    if user_choice == random_number:
        print("You guessed it right!!")
        break
    else:
        attempts += 1
        if attempts == 10:
            print("You've used all of your attempts! Game over")
            print(f"The correct guess was {random_number}")
            break
        if random_number < user_choice:
            print(f"The number is less than your guess")
        elif random_number > user_choice:
            print(f"The number is greater than your guess ")
        print(f"You've guessed it wrong, try again in {10 - attempts} attempts")