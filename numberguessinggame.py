import random

def number_guessing():
    print("Welcome to the game enter between 1 and 100")
    target_number  = random.randint(1,100)
    attempts = 0

    try:
        while True:
            user_guess = int(input("Guess the numeber between 1 and 100"))
            attempts += 1

            if user_guess == target_number:
                print("You guessed the number right")
            elif user_guess < target_number:
                print("too low try again")
            else:
                print("too high try again")
    except ValueError as e:
        print(f"The number is error prone{e}")

number_guessing()
            
        