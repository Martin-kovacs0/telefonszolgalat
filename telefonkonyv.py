import os
def listazas():
        with open('telefonkonyv2.txt','r', encoding='utf-8') as fajl:
            tartalom = fajl.read()
            print(tartalom)

def bekeres():
    input('Adja meg a nevet:')
    input('Adja meg a e-mailt:')
    input(int('Adja meg a telefonszámot:'))

while True:
    os.system('cls')
    print('Telefonkönyv')
    print('------------------------------')
    print('1. Telefonkönyv listázása ')
    print('2. Új adat bevitele')
    print('3. Keresés név szerint')
    print('4. Kilépés')
    print('5. Segédlet ')
    print('------------------------------')

    valasztas = input('Valasztás (1-5): ')
    if valasztas == '1':
        listazas()
        input('nyomj egy entert')
    if valasztas == '2':
         bekeres()
         input('nyomj egy entert')
    elif valasztas == '4':
        print('Ön kilépett a programból.')
        break
    else:
        print('Hibás menüpont választás!')
        break

    listazas()
    bekeres()