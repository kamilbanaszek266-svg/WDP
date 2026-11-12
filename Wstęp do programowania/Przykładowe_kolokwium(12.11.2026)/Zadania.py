import random


def suma_wyrazenia(n):
    """Funkcja zwraca sume 1/2 + 2/3 ... + n/(n+1)"""
    if n <= 0:
        print("Nie można wykonać obliczenia: n musi być większe od zera.")
        return None
    suma = 0
    for i in range(1, n+1):
        suma += i / (i+1)
    return round(suma, 2)

def punkty_rzutow():
    """Funkcja zwraca sumę punktów 5 rzutów kostką."""

    suma_punktow = 0
    for i in range(1,6):
        wynik_rzutu = random.randint(1,6)
        print(f"Rzut {i}: {wynik_rzutu}")
        suma_punktow += wynik_rzutu
        if wynik_rzutu == 6:
            suma_punktow += 2

    return suma_punktow

def wartosc_zamowienia(n):
    """Funkcja zwraca kwotę zapłatę po rabatach"""
    if n <= 0:
        print("Nie można wykonać obliczenia: n musi być większe od zera.")
        return None

    kwota_calkowita = 0
    for i in range(1, n+1):
        cena = float(input(f"Podaj cenę produktu {i}: "))
        liczba_sztuk = int(input(f"Podaj liczbę sztuk produktu {i}: "))

        suma_cena_produktu = cena * liczba_sztuk
        if liczba_sztuk >= 5:
            suma_cena_produktu *= 0.95
        kwota_calkowita += suma_cena_produktu
    if kwota_calkowita >= 300:
        kwota_calkowita *= 0.90
    return round(kwota_calkowita, 2)
def main():
    print("Zadanie 1")
    n = int(input("Wpisz liczbę do zadania 1: "))
    wynik = suma_wyrazenia(n)
    if wynik is not None:
        print(f"Suma wyrażenia to: {wynik:.2f}")

    print("Zadanie 2")
    print(f"Suma punktów wynosi: {punkty_rzutow()}")

    print("Zadanie 3")
    n3 = int(input("Wpisz zmienną do zadania 3: "))
    wynik3 = wartosc_zamowienia(n3)
    if wynik3 is not None:
        print(f"Kwota zamówienia wynosi: {wartosc_zamowienia()}")
main()


