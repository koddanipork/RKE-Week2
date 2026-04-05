""" 
Kirjutame programmi, mis küsib kasutajalt, mis päev on homme (tööpäev või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi.
Kasutaja sisestab ühe sõna: "tööpäev" või "puhkepäev".
Kui sisestatakse "tööpäev", siis kuvatakse: Ma lähen magama, head ööd!
Kui sisestatakse "puhkepäev", siis kuvatakse: Veel üks osa Netflixist!
 """
# Alustan programmi.
# Küsin kasutajalt: "Mis päev on homme? (tööpäev/puhkepäev)".
# Salvestan vastuse muutujasse day.
# Kui day="tööpäev", siis väljastatakse ekraanile: "Ma lähen magama, head ööd!".
# Muidu, kui day="puhkepäev", siis väljastatakse ekraanile: "Veel üks osa Netflixist!".
# Muu sisendi korral väljastatakse: "Vale väärtus!".
# Lõpetan programmi.

""" day = input("Mis päev on homme? (tööpäev/puhkepäev): ")
if day == "tööpäev":
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist!")
else:
    print("Vale väärtus!") """

""" 
Tahan osta endale uue iPhone 17 Pro, aga olen otsustanud, et krediiti ei võta. Selle asemel palkasin range ja vastutustundliku finantsnõustaja arvutiprogrammi kujul.
See programm: 
- küsib, kui palju mul praegu raha on,
- võrdleb seda iPhone 17 Pro hinnaga (2500 €)
- ja annab mulle ratsionaalse, emotsioonideta soovituse.
 """

""" print("Tere tulemast programmi 'Finantsnõustaja'!")
print("Sinu isiklik nõustaja soovitab mitte teha emotsionaalseid oste.")

money = int(input("Kui palju sul praegu raha on? Ütle ausalt! "))

if money < 2500:
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
elif money == 2500:
    print("Palju õnne, saad osta uue iPhone 17 Pro!")
else:
    print("Saad osta iPhone 17 Pro ja raha jääb veel ülegi!") """

""" 
Mul on eesmärk teha iga päev 10 000 sammu. Programm küsib kasutajalt, mitu sammu ta juba teinud on, arvutab täitmise protsendi ja annab tagasisidet.
- Üle 50 % - Alles poolel teel, liigu edasi!
- Üle 75 % - Tubli, oled peaaegu kohal
- 100 või rohkem % - Palju õnne, oled oma eesmärgi täitnud!
 """

goal = 10000
steps = int(input("Mitu sammu oled täna juba teinud? "))

percent = (steps/goal) * 100
print(f"{percent}%")

if percent < 50:
    print("Hakkad alles poole peale jõudma, liigu edasi!")
elif percent <75:
    print("Oled poolel teel, pane aga edasi!")
elif percent <100:
    print("Tubli, oled peaaegu kohal!")
else:
    print("Palju õnne, oled oma eesmärgi täitnud!")

