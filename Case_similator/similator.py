import random
import sys
from skins import skinvalues, commonskins, rareskins, epicskins, legendaryskins, mythicskins

BLUE = "\033[94m"
PURPLE = "\033[35m"
PINK = "\033[95m"
RED = "\033[91m"
GOLD = "\033[93m"
RESET = "\033[0m"

balance = 0

while True:
    print("Profit:", balance, "$")
    # The case selection area will be here.
    casename = "Legends Case"
    caseprice = 23
    print("Selected case:", casename + "(Realistic Version)", "| Case price:", caseprice, "$", "(All Factory New)")

    chances = {
        "Mil-Spec": 79.92,
        "Restricted": 15.98,
        "Classified": 3.20,
        "Covert": 0.64,
        "Special Item": 0.26
    }

    print("Enter 1 to open 1 case | Enter 2 to open 20 cases | Enter 0 to exit")
    print()
    zeroOr1 = input()
    while zeroOr1 != "1" and zeroOr1 != "2" and zeroOr1 != "0":
        print("Invalid input! Enter 1 (1x), 2 (20x) or 0 to exit:")
        zeroOr1 = input()

    if zeroOr1 == "0":
        print("Shutting down...")
        sys.exit()

    acilis_sayisi = 20 if zeroOr1 == "2" else 1

    for i in range(acilis_sayisi):
        balance = balance - caseprice
        caseopen = random.randint(1, 10000)

        if caseopen <= chances["Mil-Spec"] * 100:
            çıkan = commonskins[random.randint(1, len(commonskins)) - 1]
            print("skin:", BLUE + çıkan + RESET, " price:", skinvalues[çıkan], "$", " rarity:", BLUE + "Mil-Spec" + RESET)

        elif caseopen <= (chances["Mil-Spec"] + chances["Restricted"]) * 100:
            çıkan = rareskins[random.randint(1, len(rareskins)) - 1]
            print("skin:", PURPLE + çıkan + RESET, " price:", skinvalues[çıkan], "$", " rarity:", PURPLE + "Restricted" + RESET)

        elif caseopen <= (chances["Mil-Spec"] + chances["Restricted"] + chances["Classified"]) * 100:
            çıkan = epicskins[random.randint(1, len(epicskins)) - 1]
            print("skin:", PINK + çıkan + RESET, " price:", skinvalues[çıkan], "$", " rarity:", PINK + "Classified" + RESET)

        elif caseopen <= (chances["Mil-Spec"] + chances["Restricted"] + chances["Classified"] + chances["Covert"]) * 100:
            çıkan = legendaryskins[random.randint(1, len(legendaryskins)) - 1]
            print("skin:", RED + çıkan + RESET, " price:", skinvalues[çıkan], "$", " rarity:", RED + "Covert" + RESET)

        elif caseopen <= (chances["Mil-Spec"] + chances["Restricted"] + chances["Classified"] + chances["Covert"] + chances["Special Item"]) * 100:
            çıkan = mythicskins[random.randint(1, len(mythicskins)) - 1]
            print("skin:", GOLD + çıkan + RESET, " price:", skinvalues[çıkan], "$", " rarity:", GOLD + "Special Item" + RESET)

        balance = balance + skinvalues[çıkan]

    print()
    continue
