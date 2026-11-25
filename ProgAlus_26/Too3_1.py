
while True:
    print("\nsaad valida:")
    valik=input("Ülesanded 1-10, 0 - väljumiseks => ")

    if valik == "1":
        print("\n1. sisestatakse 15 arvu. määrata, mitu neist on täisarvud")
        for i in range(15):
            try:
                arv = float(input(f"sisesta {i+1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv")
                else:
                    print(f"{arv} ei ole täisarv")
            except ValueError:
                print("pole arv")

    elif valik == "2":
        print("\n2. küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A")
        summa = 0
        while True:
            try:
                A = int(input("sisesta natruaalarv A: "))
                if A < 1:
                    print("palun sisesta natruaalarv (A >= 1)")
                    continue
                else:
                    break
            except ValueError:
                print("sisesta õige täisarv")
        for i in range(1, A + 1):
            summa += 1
        print(f"kõigi natruaalarvude summa vahemikus 1 kuni {A} on: {summa}")

    elif valik == "3":
        print("\n3. sisestatakse 8 arvu, leida nende korrutis (ainult positiivse arvude puhul)")
        korrutis = 1
        for i in range(8):
            try:
                arv = float(input(f"sisesta {i+1}. arv: "))
                if arv > 0:
                    korrutis *= arv
                else:
                    print(f"{arv} ei ole positiivne arv")
            except ValueError:
                print("peaksid panema arvu")
        print(f"positiivse arvude korrutis on: {korrutis}")

    elif valik == "4":
        print("\n4. programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20")
        for i in range(10, 21):
            print(f"{i} ruut on: {i**2}")

    elif valik == "5":
        print("\n5. programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast. N väärtus sisestatakse klaviatuurilt")
        while True:
            try:
                N = int(input("sisesta täisarv N: "))
                break
            except ValueError:
                print("sisesta õige täisarv")
        summa = 0
        for i in range(N):
            try:
                arv = float(input(f"sisesta {i+1}. arv: "))
                if arv < 0:
                    summa += arv
            except ValueError:
                print("peaksid panema arvu")
        print(f"negatiivsete arvude summa on: {summa}")

    elif valik == "6":
        print("""\n6. klaviatuurilt sisestatakse N arvu. programm, mis määrab sisestatud arvude seast:
        negatiivsete arvude arvu,
        positiivsete arvude arvu,
        nullide arvu""")
        negatiivsed = 0
        positiivsed = 0
        nullid = 0
        for i in range(N):
            try:
                arv = float(input(f"sisesta {i+1}. arv: "))
                if arv < 0:
                    negatiivsed += 1
                elif arv > 0:
                    positiivsed += 1
                else:
                    nullid += 1
            except ValueError:
                print("peaks panema arvu")
        print(f"negatiivsete arvude arv: {negatiivsed}")
        print(f"positiivsete arvude arv: {positiivsed}")
        print(f"nullide arv: {nullid}")

    elif valik == "7":
        print("\nväljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B]")
        while True:
            try:
                A = int(input("sisesta täisarv A: "))
                B = int(input("sisesta täisarv B: "))
                K = int(input("sisesta täisarv K: "))
                if A > B:
                    print("a peaks olema väiksem või võrdne B-ga!!")
                    continue
                if K == 0:
                    print("k ei tohi olla 0!!")
                    continue
                break
            except ValueError:
                print("peaksid panema arvu")
        for i in range(A, B + 1):
            if i % K == 0:
                print(f"{i} on {K}-ga jaguv")

    elif valik == "8":
        from random import *
        print("\n8. mini-loterii programm (28)")
        õige_num = randint(1, 10)
        katse = 1
        while True:
            try:
                arv = int(input("arva ära mis võiks olla õige arv(1-10) > "))
                if arv == õige_num:
                    print(f"võitsite, arv oli {õige_num}, teil võttis {katse} katset")
                    break
                else:
                    print("arvasite valesti, proovi uuesti")
                    katse += 1
                    continue
            except ValueError:
                print("sisesta arv")

    elif valik == "9":
        print("\n9. programm, mis väljastab veeruna kasutaja määratud arvu korrutustabeli (17)")
        try:
            arv = int(input("sisesta arv: "))
            for i in range(11):
                print(f"{arv}*{i} = {arv*i}")
                i += 1
        except ValueError:
            print("peaksid panema arvu")

    elif valik == "10":
        print("\n10. Spongebob praeb kotlette (31)")
        try:
            K = int(input("mitu kotletti? "))
            M = int(input("kui palju mahub pannile? "))
            kogus = 0
            if K > M:
                while True:
                    K-=M
                    kogus += 1
                    if K < M:
                        print(f"kasutada tuli {kogus} täis pannitäit, viimaseks panniks jäi {K} kotletti")
                        break
            else:
                print("saab kasutada ühte panni")
        except ValueError:
            print("peaksid panema arvu")

    elif valik == "0":
        print("\nväljun..")
        break

    else:
        print("vale")