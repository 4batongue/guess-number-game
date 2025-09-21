import random

print("Guess the Number Game!")
n = int(input("Enter the minimum number: "))
m = int(input("Enter the maximum number: "))

if n > m:
    print("Invalid range. Minimum must be <= maximum.")
else:
    target = random.randint(n, m)
    attempts = 0

    while True:
        guess = int(input("Guess the number: "))
        attempts += 1
        if guess == target:
            print(f"Correct! You guessed it in {attempts} tries.")
            break
        elif guess < target:
            print("Too low!")
        else:
            print("Too high!")
