import random
secret_number = random.randint(1,50)
attempt = 0

try:
    while True:
        guess = int(input("Make a guess :"))
        attempt +=1

        if guess > secret_number and guess <= 50:
            print("Too high Try again!")

        elif guess == secret_number:
            print(f"You Guessed it right in {attempt} attempts")
            break

        elif guess < secret_number and guess >= 1:
            print("Too low Try again!")

        else:
            print("Please input your 1-50 number only")
except ValueError:
    print("Integer value only")