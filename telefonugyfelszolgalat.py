import os
os.system('cls')

import os

adatfajl = "telefonkonyv.csv"
segedfjl = "segedlet.txt"


def fajl_inicializalas():
    """Létrehozza az alapértelmezett fájlokat, ha még nem léteznek."""
    if not os.path.exists(adatfajl):
        with open(ADAT_FAJL, "w", encoding="utf-8") as f:
            f.write("Kis Pista;30/234 5678;kis.pista@email.hu\n")
            f.write("Nagy Béla;20/231 1234;nagy.bela@email.hu\n")
            f.write("Gőz Géza;30/678 9876;goz.geza@email.hu\n")
            f.write("Sas Sándor;70/324 5444;sas.sandor@email.hu\n")
            f.write("Vas Ilona;20/231 4322;vas.ilona@email.hu\n")

    if not os.path.exists(SEGEDLET_FAJL):
        with open(SEGEDLET_FAJL, "w", encoding="utf-8") as f:
            f.write("=== TELEFONKÖNYV SEGÉDLET ===\n")
            f.write(
                "Ez a program névjegyek (név, telefonszám, e-mail) kezelésére szolgál.\n\n"
            )
            f.write("Menüpontok működése:\n")
            f.write("1. Listázás: Megjeleníti az összes mentett kontaktot.\n")
            f.write(
                "2. Új adat: Új személyt rögzít, ha a neve még nem szerepel a listában.\n"
            )
            f.write(
                "3. Keresés: Név alapján kikeresi a telefonszámot és az e-mail címet.\n"
            )
            f.write("4. Kilépés: Bezárja az alkalmazást.\n")
            f.write("5. Segédlet: Megjeleníti ezt a tájékoztató szöveget.\n")


def adatok_beolvasasa():
    """Beolvassa a CSV fájl tartalmát egy listába."""
    kontaktok = []
    if os.path.exists(ADAT_FAJL):
        with open(ADAT_FAJL, "r", encoding="utf-8") as f:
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


def telefonkonyv_listazasa():
    """1. menüpont: Kilistázza a telefonkönyv tartalmát."""
    kontaktok = adatok_beolvasasa()
    print(f"\n{'Név':<20} {'Telefonszám':<18} {'E-mail cím'}")
    print("-" * 60)
    if not kontaktok:
        print("A telefonkönyv jelenleg üres.")
    else:
        for k in kontaktok:
            print(f"{k['nev']:<20} {k['telefon']:<18} {k['email']}")
    print()


def uj_adat_bevitele():
    """2. menüpont: Új kontakt felvétele névellenőrzéssel."""
    print("\n--- Új adat bevitele ---")
    uj_nev = input("Név: ").strip()

    if not uj_nev:
        print("A név megadása kötelező!\n")
        return

    kontaktok = adatok_beolvasasa()
    for k in kontaktok:
        if k["nev"].lower() == uj_nev.lower():
            print("Van már ilyen név a telefonkönyvben!\n")
            return

    uj_telefon = input("Telefonszám: ").strip()
    uj_email = input("E-mail cím: ").strip()

    with open(ADAT_FAJL, "a", encoding="utf-8") as f:
        f.write(f"{uj_nev};{uj_telefon};{uj_email}\n")

    print("Az új adat sikeresen mentve!\n")


def kereses_nev_szerint():
    """3. menüpont: Keresés név alapján."""
    print("\n--- Keresés név szerint ---")
    keresett_nev = input("Keresett név: ").strip()

    kontaktok = adatok_beolvasasa()
    for k in kontaktok:
        if k["nev"].lower() == keresett_nev.lower():
            print(f"Találat -> Telefonszám: {k['telefon']} | E-mail: {k['email']}\n")
            return

    print("Nincs ilyen név a telefonkönyvben!\n")


def segedlet_megjelenitese():
    """5. menüpont: Segédlet beolvasása txt fájlból."""
    print()
    if os.path.exists(SEGEDLET_FAJL):
        with open(SEGEDLET_FAJL, "r", encoding="utf-8") as f:
            print(f.read())
    else:
        print("A segedlet.txt fájl nem található!")
    print()


def menu_megjelenitese():
    """Kirajzolja a főmenüt."""
    print("Telefonkönyv")
    print("-----------------------------------")
    print("1. Telefonkönyv listázása")
    print("2. Új adat bevitele")
    print("3. Keresés név szerint")
    print("4. Kilépés")
    print("5. Segédlet")
    print("---------------------------------")


def main():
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
            print("Hibás menüpont választás!\n")




