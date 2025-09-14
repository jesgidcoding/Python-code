
import random
import time


print("Welcome to the Guessing game")

def main():
    lives = 5
    print(f"\nPlease NOTE: pick numbers thet ranges from 1 - 10.\nAnd you have {lives} lives, so use them wisely")
    while True:
        try:
            player= int(input("You choose = "))
        except ValueError:
            print("Only numbers should be entered sorry :(")
        else:
            computer = random.choice(list(range(10)))

            if player >= 10 or player < 0:
                print("\nPLEASE FOLLOW THE INSTRUCTION")
                time.sleep(1)
                main()
            else:
                print(f"Computer chooses = {computer}\n") 
                if player == computer:
                    lives += 1
                    print(f"Correct!, you have choosen the lucky number;\n you now have additional 1 life making = {lives} lives")
                    continue
                else:
                    lives -= 1
                    print(f"Wrong number, you have {lives} lives left")
                    if lives == 0:
                        print("You have no more lives left! so sorry")
                        time.sleep(1)
                        y = str(input("\nWould you like to try again?")).lower()
                        if y == "yes":
                            time.sleep(1.4)
                            main()
                        else:
                            time.sleep(1)
                            print("Goodbye")
                            exit()
main()
                
                
            
            