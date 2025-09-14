def main():

    import time
    password = 1403
    trials = 5
    Time = 5


    while True:
        try:
            x = int(input("\nEnter your password = "))
        except ValueError:
            print("\nDigits need to be entered not any other thing else")
        else: 
            if x != password:
                trials -= 1
                print(f"Wrong password, try again")
                if trials == 0:
                    print(f"Trials exceeded! wait for {Time}secs")
                    time.sleep(Time)
                    main()
            else:
                print("Correct, you have been authenticated")
                exit()
main()
