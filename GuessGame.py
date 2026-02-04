import random

n = random.randint(1, 100)
print("Guess the number (1-100)!")

while True:
    try:
        g = int(input("Your guess: "))
        
        # --- INPUT VALIDATION ---
        if g < 1 or g > 100:
            print("Please guess a number between 1 and 100 only!")
            continue  # Skips the rest of the loop and asks again
        # -----------------------------------

        if g < n: 
            print("Too low!")
        elif g > n: 
            print("Too high!")
        else: 
            print("You won!")
            break
            
    except ValueError:
        print("Please enter a valid number, not text!")
