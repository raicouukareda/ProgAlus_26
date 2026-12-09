# VARIANT HINDELE 4 - Arvu uurimine

print("*** Arvu uurimine ***")
print()
while True: # puudus koolon : , lisasin
    try:
        arv = abs(int(input("Sisesta täisarv => "))) # lõppus puudus sulg ) , lisasin
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0: # jutumärkidega " ei tööta, kustutasin jutumärgid
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0 # kaks võrdusmärki, kustutasin ühe võrdusmärgi
    while b > 0:
        number = b % 10
        summa += number # pluss ja võrdusmärk olid tagurpidi
        if number > suurim: # '<' oli vale, muutsin selle '>'
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa) # puudus koma enne summa, lisasin
    print("Suurim number:", suurim)
    print()
    tagurpidi = 0
    b = arv # lisasin b=arv
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv: # puudus üks võrdusmärk, lisasin
        print("Arv on palindroom") # kaks erinevat märki " ja ', panin mõlematele " 
    else: # puudus koolon : , lisasin
        print("Arv ei ole palindroom")