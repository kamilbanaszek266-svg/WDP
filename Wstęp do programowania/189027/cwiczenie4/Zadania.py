print("Zadanie 1")
def zad1():
    zad1a = float(input("Wpisz liczbę zmiennoprzecinkową: "))
    if zad1a >= 0:
        print(f"Wartość bezwględna wynosi: {zad1a}")
    elif zad1a < 0:
        print(f"Wartość bezwzględna wynosi: {zad1a*(-1)}")
    else:
        print("Nie ma wartości bezwględnej")
zad1()
print("Zadanie 2")
def sgn(zad2x):
    if zad2x > 0:
         return 1
    elif zad2x < 0:
        return -1
    else:
        return 0
    return(zad2x)
def main():
    zad2x = float(input("Wczytaj liczbę zmiennoprzecinkową: "))
    print(sgn(zad2x))
main()

print("Zadanie 3")
def zad3():
    zad3a = int(input("Wpisz liczbę a: "))
    zad3b = int(input("Wpisz liczbę b: "))
    if zad3a!=0:
        zad3x = -zad3b / zad3a
        print (f"X={zad3x}")
    elif zad3a>0 and zad3b==0:
        print("Rozwiązanie ma nieskończenie wiele.")
    else:
        print("Nie ma rozwiązań.")

zad3()
print("Zadanie 4")
#def zad4():
    #zad4n = float(input("Podaj liczbę: "))
    #for i in range()
#zad4()

print("Zadanie 5")
import math


def poprawne_boki(a, b, c):
    return (a + b > c) and (a + c > b) and (b + c > a)


def obwod_trojkata(a, b, c):
    return a + b + c


def pole_trojkata(a, b, c):
    p = obwod_trojkata(a, b, c) / 2
    pole = math.sqrt(p * (p - a) * (p - b) * (p - c))
    return pole


def main():
    a = float(input("Podaj bok A: "))
    b = float(input("Podaj bok B: "))
    c = float(input("Podaj bok C: "))

    if not poprawne_boki(a, b, c):
        print("To nie są boki trójkąta!")
    else:
        obwod = obwod_trojkata(a, b, c)
        pole = pole_trojkata(a, b, c)
        print(f"Obwód trójkąta wynosi: {obwod}")
        print(f"Pole trójkąta wynosi: {pole}")
main()
print("Zadanie 6")
import random
def GRA_P_K_N():
    dostepne_ruchy = ["papier", "kamien", "nozyce"]
    punkty_gracz = 0
    punkty_komp = 0
    for runda in range(1, 6):
        print(f"Runda {runda}")
        gracz = input("Wybierz (papier, kamien, nozyce): ").lower()
        if gracz != 'kamien' and gracz != 'papier' and gracz != 'nozyce':
            print("Niepoprawny ruch: ")
        else:
            komputer = random.choice(dostepne_ruchy)
            print(f"Gracz wybrał: {gracz}")
            print(f"Komputer wybrał: {komputer}")

            if gracz == komputer:
                print("Remis!")
            elif (gracz == 'papier' and komputer == 'kamien') or (gracz == 'kamien' and komputer == 'nozyce') or (gracz == 'nozyce' and komputer =='papier'):
                print("Gracz wygrywa rundę!")
                punkty_gracz += 1
    else:
        print("Komputer wygrał rundę!")
        punkty_komp += 1
    print(f"Wynik: Punkty gracza {punkty_gracz} - Punkty komputera {punkty_komp}")
    print("----- KONIEC GRY -----")
    if punkty_gracz > punkty_komp:
        print("Wygrał całą grę gracz!")
    elif punkty_komp > punkty_gracz:
        print("Wygrał całą grę komputer!")
GRA_P_K_N()