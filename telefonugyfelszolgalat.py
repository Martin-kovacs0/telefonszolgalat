import os
os.system('cls')

import os

adatfajl = "telefonkonyv.csv"
segedfjl = "segedlet.txt"


def A():
    
    if not os.path.exists(adatfajl):
        with open(adatfajl, "w", encoding="utf-8") as f:
            f.write("Kis Pista;30/234 5678;kis.pista@email.hu")
            f.write("Nagy Béla;20/231 1234geza@email.hu")
            f.write("Sas Sándor;70/324 5444;sas.sandor@email.hu")
            f.write("Vas Ilona;20/231 4322;vas.;nagy.bela@email.hu")
            f.write("Gőz Géza;30/678 9876;goz.ilona@email.hu")

    if not os.path.exists(segedfjl):
        with open(segedfjl, "w", encoding="utf-8") as f:
            f.write("=== TELEFONKÖNYV SEGÉDLET ===")
            f.write(
                "Ez a program névjegyek (név, telefonszám, e-mail) kezelésére szolgál."
            )
            f.write("Menüpontok működése:")
            f.write("1. Listázás: Megjeleníti az összes mentett kontaktot.")
            f.write(
                "2. Új adat: Új személyt rögzít, ha a neve még nem szerepel a listában."
            )
            f.write(
                "3. Keresés: Név alapján kikeresi a telefonszámot és az e-mail címet."
            )
            f.write("4. Kilépés: Bezárja az alkalmazást.")
            f.write("5. Segédlet: Megjeleníti ezt a tájékoztató szöveget.")


def B():
    
    kontaktok = []
    if os.path.exists(adatfajl):
        with open(adatfajl, "r", encoding="utf-8") as f:
            for sor in f:
                sor = sor.strip()
                if sor:
                    reszek = sor.split(";")
                    if len(reszek) == 3:
                        kontaktok.append({
                            "nev": reszek[0],
                            "telefon": reszek[1],
                            "email": reszek[2],
                        })
    return kontaktok


def C():
   
    kontaktok = adatok_beolvasasa()
    print(f"\n{'Név':<20} {'Telefonszám':<18} {'E-mail cím'}")
    print("-" * 60)
    if not kontaktok:
        print("A telefonkönyv jelenleg üres.")
    else:
        for k in kontaktok:
            print(f"{k['nev']:<20} {k['telefon']:<18} {k['email']}")
    print()


def D():
    
    print("\n--- Új adat bevitele ---")
    uj_nev = input("Név: ").strip()

    if not uj_nev:
        print("A név megadása kötelező!")
        return

    kontaktok = adatok_beolvasasa()
    for k in kontaktok:
        if k["nev"].lower() == uj_nev.lower():
            print("Van már ilyen név a telefonkönyvben!")
            return

    uj_telefon = input("Telefonszám: ").strip()
    uj_email = input("E-mail cím: ").strip()

    with open(adatfajl, "a", encoding="utf-8") as f:
        f.write(f"{uj_nev};{uj_telefon};{uj_email}")

    print("Az új adat sikeresen mentve!")


def E():
    
    print("\n--- Keresés név szerint ---")
    keresett_nev = input("Keresett név: ").strip()

    kontaktok = adatok_beolvasasa()
    for k in kontaktok:
        if k["nev"].lower() == keresett_nev.lower():
            print(f"Találat -> Telefonszám: {k['telefon']} | E-mail: {k['email']}")
            return

    print("Nincs ilyen név a telefonkönyvben!")


def F():
    
    print()
    if os.path.exists(segedfjl):
        with open(adatfajl, "r", encoding="utf-8") as f:
            print(f.read())
    else:
        print("A segedlet.txt fájl nem található!")
    print()


def G():
    """Kirajzolja a főmenüt."""
    print("Telefonkönyv")
    print("-----------------------------------")
    print("1. Telefonkönyv listázása")
    print("2. Új adat bevitele")
    print("3. Keresés név szerint")
    print("4. Kilépés")
    print("5. Segédlet")
    print("---------------------------------")


def H():
    fajl_inicializalas()

    while True:
        menu_megjelenitese()
        valasztas = input("Választás(1-5.): ").strip()

        if valasztas == "1":
            telefonkonyv_listazasa()
        elif valasztas == "2":
            uj_adat_bevitele()
        elif valasztas == "3":
            kereses_nev_szerint()
        elif valasztas == "4":
            print("Ön kilépett a programból.")
            break
        elif valasztas == "5":
            segedlet_megjelenitese()
        else:
            print("Hibás menüpont választás!")

#Főeljárások
A()
B()
C()
D()
E()
F()
G()
H()

