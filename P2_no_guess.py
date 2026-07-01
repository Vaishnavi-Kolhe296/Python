import random
secret_number = random.randint(1,10)

while True:
    guess = int(input("guess the number = "))
    
    if guess == secret_number:
        print("congratulation! youu guessed it right")
        break
    elif guess < secret_number:
        print("too loww try again")
    else: 
        print("too high try again")