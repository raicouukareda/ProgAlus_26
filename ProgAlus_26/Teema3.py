while True:
    print("vali tsükkel:")
    print("1. while tingimusega")
    print("2. while True ja break")
    print("3. for-tsükkel")
    print("4. välju")
    valik = input("sisesta enda valik (1-4): ")
    if valik == "1":
        # Väljastame paaritud arvud kuni 30
        # while tingimusega
        print("\nPaaritud arvud kuni 30, kasutame while tingimusega")
        x = 0
        while x < 30:
            if x % 2 == 1:
                print(x, end=" ")
            x += 1

    elif valik == "2":
        # while True ja break
        print("\nPaaritud arvud kuni 30, kasutame while True ja break")
        x = 0
        while True:
            if x % 2 == 1:
                print(x, end=" ")
            x += 1
            if x >= 30:
                break

    elif valik == "3":
        # for-tsükkel
        print("\nPaaritud arvud kuni 30, kasutame for-tsükklit")
        for x in range(30):    #range(0,30,1) annab vahemiku 0,1,2,...,29
            if x % 2 == 1:
                print(x, end=" ")

    elif valik == "4":
        print("väljun..")
        break

    else:
        print("ei saa\n")