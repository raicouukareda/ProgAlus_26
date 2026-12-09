# täring

import random

print("täringumäng, kes saab 21?")
print()
täringnumb = [1, 2, 3, 4, 5, 6]
mängja1 = 0
mängja2 = 0

mängja1nimi = input("pane esimese mängja nimi: ")
mängja2nimi = input("pane teise mängja nimi: ")

while True:
    esimvalik = input(f"\nkas {mängja1nimi} soovib visata täringut? (jah/ei) ")
    if esimvalik.lower()=="jah":
        roll = random.choice(täringnumb)
        mängja1 = roll + mängja1
        if mängja1 > 21:
            print(f">! {mängja1nimi} viskas täring, sai {roll}, tal on {mängja1} ehk {mängja1nimi} kaotas lol")
            print(f"!! {mängja2nimi} võitis !!")
            break
        elif mängja1 == 21:
            print(f">! {mängja1nimi} viskas täring, sai {roll}, ta sai täpselt {mängja1} ehk võitis what")
            print(f"!! {mängja1nimi} võitis !!")
            break
        else:
            print(f"> {mängja1nimi} viskas täring, sai {roll}, tal on nüüd {mängja1}")
            
            teinevalik = input(f"\nkas {mängja2nimi} soovib visata täringut? (jah/ei) ")
            if teinevalik.lower()=="jah":
                roll = random.choice(täringnumb)
                mängja2 = roll + mängja2
                if mängja2 > 21:
                    print(f">! {mängja2nimi} viskas täring, sai {roll}, tal on {mängja2} ehk {mängja2nimi} kaotas lol")
                    print(f"!! {mängja1nimi} võitis !!")
                    break
                elif mängja2 == 21:
                    print(f">! {mängja2nimi} viskas täring, sai {roll}, ta sai täpselt {mängja2} ehk võitis what")
                    print(f"!! {mängja2nimi} võitis !!")
                    break
                else:
                    print(f"> {mängja2nimi} viskas täring, said {roll}, tal on nüüd {mängja2}\n{mängja1nimi}: {mängja1}\n{mängja2nimi}: {mängja2}")
                    continue
            else:
                print(f"skip, {mängja2nimi} ei viskanud täring, jääb {mängja2}\n{mängja1nimi}: {mängja1}\n{mängja2nimi}: {mängja2}")
                continue

    else:
        print(f"skip, {mängja1nimi} ei viskanud täring, jääb {mängja1}")
        teinevalik = input(f"\nkas {mängja2nimi} soovib visata täringut? (jah/ei) ")
        if teinevalik.lower()=="jah":
            roll = random.choice(täringnumb)
            mängja2 = roll + mängja2
            if mängja2 > 21:
                print(f">! {mängja2nimi} täring, sai {roll}, tal on {mängja2} ehk {mängja2nimi} kaotas lol")
                print(f"!! {mängja1nimi} võitis !!")
                break
            elif mängja2 == 21:
                print(f">! {mängja2nimi} viskas täring, sai {roll}, ta sai täpselt {mängja2} ehk võitis what")
                print(f"!! {mängja2nimi} võitis !!")
                break
            else:
                print(f"> {mängja2nimi} viskas täring, said {roll}, tal on nüüd {mängja2}\n{mängja1nimi}: {mängja1}\n{mängja2nimi}: {mängja2}")
                continue
        else:
            print(f"\n! mõlemad mängjad skip, mäng on läbi")
            print(f"{mängja1nimi}: {mängja1}\n{mängja2nimi}: {mängja2}")
            if mängja1 > mängja2:
                print(f"!! {mängja1nimi} võitis !!")
                break
            elif mängja1 < mängja2:
                print(f"!! {mängja2nimi} võitis !!")
                break
            elif mängja1 == mängja2:
                print(f"!! mitte keegi ei võitnud, viik !!")
                break