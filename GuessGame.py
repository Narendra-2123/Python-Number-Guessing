import random
n = random.randint(1, 100)
print("Guess the number (1-100)!")
while True:
    g = int(input("Your guess: "))
    if g < n: print("Too low!")
    elif g > n: print("Too high!")
    else: 
        print("You won!")
        break