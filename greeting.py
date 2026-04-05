name = input("Palun sisestage oma perekonnanimi: ")
sugu = input("Kas olete mees ('m') või naine ('n')?")

if sugu == "m":
    print (f"Tere, härra {name}!")

elif sugu == "M":
    print (f"Tere, härra {name}!")

elif sugu == "n":
    print (f"Tere, proua {name}!")

elif sugu == "N":
    print (f"Tere, proua {name}!")

else:
    print (f"Tere tulemast, {name}! (sugu ei olegi tähtis).")
