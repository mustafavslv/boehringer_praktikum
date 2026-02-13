#Hilfsmittel;
# int = 5 , double = 5.1 , str = ("Hallo") , 



warenlager = {
    
    "Bananen": {"menge": 40, "preis": 0.50}, 
    "Birnen": {"menge": 105, "preis": 1},
    "Kirschen": {"menge": 60, "preis": 0.3},
}
print("Wilkommen im Warenlager ")
while True:
    print("1. Neuen Artikel hinzufuegen.")
    print("2. Artikel entfernen.")
    print("3. Artikel anzeigen")
    print("4. Beenden")
    benutzereingabe = input("Bitte waehlen Sie eine Option! ")
    if benutzereingabe == "1":
        artikel = str(input("Welchen Artikel möchten Sie hinzufuegen?\n "))
        anzahl = int(input("Wie viel möchtest du hinzufuegen?\n "))
        preis = float(input("Wie viel kostet der Artikel pro Stueck? \n"))
        warenlager[artikel] = anzahl
        print("Es sind " + str(anzahl) + " "+ artikel + " vorhanden. Es kostet jeweils " + str(preis) + "\n")
    elif benutzereingabe == "2":
        print(warenlager)
        artikel = input("Welchen Artikel möchten Sie entfernen?\n ")
        anzahl = int(input("Wie viel möchten Sie entfernen?\n "))
        warenlager[artikel] -= anzahl 
        print("Sie haben " + str(anzahl) + " Stueck von dem Artikel " + artikel + " entfernt, \n ")
        print("Aktueller Lagerstand: " + str(warenlager) + " \n")
    elif benutzereingabe == "3":
        artikel = input("Welchen Artikel möchten Sie angezeigt haben? ")
        print(warenlager[artikel])
    elif benutzereingabe == "4":
        break
    else:
        print("Ungueltige Angabe.")