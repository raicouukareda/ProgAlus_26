from random import *

# ostud = ["piim", "sai", "leib", "õun", "juust"]
# hinnad=[]
# for i in range(len(ostud)):
#     hind=round(uniform(0.5, 3), 2)
#     hinnad.append(hind)
# print("tere tulemast ostunimekirja programmi nig")
# print("on olemas: ", ostud)
# print("hinnad on: ", hinnad)
# for i in range(len(ostud)):
#     print(f"{ostud[i]} - {hinnad[i]} €")
# ostukorv=[]
# for ost in ostud:
#     vastus = input(f"kas soovid osta {ost}? (jah/ei) ")
#     if vastus.lower()=="jah":
#         while True:
#             kogus=input(f"kui palju {ost} soovid osta? ")
#             if kogus.isdigit():
#                 kogus = int(kogus)
#                 summa = kogus * hinnad[ostud.index(ost)]
#                 ostukorv.append((ost, kogus, hinnad[ostud.index(ost)], summa))
#                 break
#             else:
#                 print("pane number")
#         break
#     elif vastus.lower()=="ei":
#         break
#     else:
#         print("nii ei saa")
#         continue

# kokku = 0
# for ost in ostukorv:
#     kokku += ost[3]
# print("tšekk:")
# for ost in ostukorv:
#     print(f"{ost[0]} - {ost[1]} tk - {ost[2]} € - ost {ost[3]} €")
# print(f"kokku: {kokku} €")

# ostud.append("kott")
# ostud.insert(0, "munad") #lisame algusesse
# ostud.remove("leib") #eemaldame leiva
# ostud.sort() #sorteerime tähestiku järgi
# for i, toode in enumerate(ostud, 1): #1-sta numbrist alustamine
#     print(f"{i}. {toode}")

# #2. Hinded
# #Antud hinnete list
# #Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim ning mittu viit on
# hinded=[3, 5, 4, 2, 5, 1, 4, 5, 3, 2]
# print("hinnete arv:", len(hinded))
# print("keskmine hinne:", round(sum(hinded) / len(hinded), 2))
# print("parim hinne:", max(hinded))
# print("halvim hinne:", min(hinded))
# print("viite on:", hinded.count(5))

# #3. Nädalapäev
# #Salvesta nädalapäevade nimed listi
# #Küsi number 1-7 ja väljasta vatsav päev ilma if..elif-ahelata, kasutades indeksit. Kontrolli, et number oleks õiges vahemikus
# nädalapäevad = ["esmaspäev", "teisipäev", "kolmapäev", "neljapäev", "reede", "laupäev", "pühapäev"]
# while True:
#     päev = input("sisesta nädalapäeva number (1-7): ")
#     if päev.isdigit():
#         päev = int(päev)
#         if 1 <= päev <= 7:
#             print("nädalapäev:", nädalapäevad[päev - 1])
#             break
#         else:
#             print("midagi läks valesti")
#     else:
#         print("midagi läks valesti")

# #4. Viis arvu
# #Küsi kasutajalt 5 arvu ja salvesta neid listi
# #Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna
# arvud = []
# for i in range(5):
#     while True:
#         arv = input(f"sisesta {i+1}. arv: ")
#         try:
#             arv = float(arv)
#             arvud.append(arv)
#             break
#         except ValueError:
#             print("midagi läks valesti")
# print("sisestatud arvud:", arvud)
# print("tagurpidi:", arvud[::-1]) #või arvud.reverse()
# print("kasvavalt: ", sorted(arvud))
# print("kahanevalt: ", sorted(arvud, reverse=True))

# #5. Paaris ja paaritu
# #Loo 10 juhusliku arvuga list (1-100). (randint(1, 100))
# #Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud
# #Väljasta mõlemad listid ja nende pikkused
# arvud = []
# paaris = []
# paaritu = []
# for i in range(10):
#     arv = randint(1, 100)
#     arvud.append(arv)
#     if arv % 2 == 0:
#         paaris.append(arv)
#     else:
#         paaritu.append(arv)
# print("paarisarvud:", paaris, "\npaarisarvude arv:", len(paaris))
# print("paaritud arvud:", paaritu, "\npaaritud arvude arv:", len(paaritu))

# #6. Pikim Sõna
# #Küsi lause. Väljasta sõnade arv, pikim sõna ja sõnad tähestiku järjekorras
# lause = input("sisesta lause: ")
# sõnad = lause.split()
# print("sõnade arv:", len(sõnad))
# print("pikim sõna:", max(sõnad, key=len))
# print("sõnad tähestiku järjekorras:", sorted(sõnad))