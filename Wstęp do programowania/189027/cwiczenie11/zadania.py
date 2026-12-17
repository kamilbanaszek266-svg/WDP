def policz_znaki(napis):
    znaki = {}
    for znak in napis:
        znaki[znak] = znaki.get(znak, 0) + 1
    return znaki

def policz_litery(napis):
    litery = {}
    for litera in napis:
        if litera.isalpha():
            litery[litera] = litery.get(litera, 0) + 1
    return litery

def policz_bez_wielkosci(napis):
    liczby = {}
    for liczba in napis:
        if liczba.isalpha():
            liczby[liczba] = liczby.get(liczba, 0) + 1
    return liczby

def najczestsza_litera(napis):
    naj_litery = policz_bez_wielkosci(napis)
    if not naj_litery:
        return None
    return max(naj_litery, key=naj_litery.get)

def licz_wczyt_klaw():
    liczenie = {}
    while True:
        wpis = input("Wpisz liczbę całkowitą: ")
        if wpis == '':
            break
        try:
            licz = int(wpis)
        except ValueError:
            print("To nie jest liczba całkowita.")
            continue
        liczenie[licz] = liczenie.get(licz, 0) + 1

    return liczenie

def main():
    print("Zadanie 1")
    print("a)")
    napis = input("Wpisz napis: ")
    print(policz_znaki(napis))

    print("b)")
    napis = input("Wpisz napis: ")
    print(policz_litery(napis))

    print("c)")
    napis = input("Wpisz napis: ").lower()
    print(policz_bez_wielkosci(napis))

    print("d)")
    napis = input("Wpisz napis: ").lower()
    print(najczestsza_litera(napis))

    print("Zadanie 2")
    print(licz_wczyt_klaw())
main()