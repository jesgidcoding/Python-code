import time
password = 1403
trials = 5

def main():
    while True:
        try:
            x = int(input("Enter your password = "))
        except ValueError:
            print("Digits need to be entered not any  other thing else")
        else: 
            if x != password:
                trials -= 1
                print(f"Wrong password you have {trials} trials left, try again")
                if trials == 0:
                    print("Trials exceeded!, try again in 30 seconds")
                    time.sleep(30)
                    main()
                continue
            else:
                print("Correct, you have been authenticated")
                break
