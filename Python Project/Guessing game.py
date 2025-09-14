import random

lives = 5
print(f"\nWelcome to the Guessing game, please NOTE: pick numbers thet ranges from 1 - 9 inclusive\nAnd you have {lives} lives, so use them wisely\n")

while True:
    y = int(input("You choose = "))
    x = list(range(10))
    computer = random.choice(x)

    print(f"Computer chooses = {computer}\n")

    if y == computer:
        lives += 1
        print(f"Correct you have choosen the right number, you now have {lives} lives")
        continue
    else:
        lives -= 1
        print(f"Wrong number, you have {lives} lives left")
        if lives == 0:
            print("You have no more lives left! so sorry")
            break
