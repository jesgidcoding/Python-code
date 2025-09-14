x = dict(
    Buscuit = 30,
    Sweet = 20,
    Bread = 25,
    Toothpaste = 20,
    Soap = 15,
    Indomie = 17,
    Toy = 35
)
l = list(x.items())
print(l)
print("These are the list of goods available; ")
for i in x:
    print(i, x[i], end =' ')

while True:
    try:
        ch = int(input("\n1. Add\n2. Done\n3. Exit\nWhat is your decision = "))
    except ValueError:
        print("Error, choose only digits")

    if ch == 1:
        pn = str(input("\nEnter product name = "))
        if pn not in x:
            print(f"{pn} is not available\nCheck the list of goods avalable")
        else:
            q = int(input("Enter quantity = "))
    elif ch == 2:
        print("\nGROCERY LIST")  
        print("{} = {}".format(pn, q))
    else:
        print("Thank you for purchasing from JesGid Supermarket")
        break
