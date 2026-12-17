print("Zadania 1")

print("a)")
zad1an = int(input("Podaj ilość liczb naturalnych: "))
zad1acounter = 0
for zad1a in range (zad1an):
    zad1ann = int(input("Podaj liczbę naturalną: "))
    if zad1an % 2 == 1:
        zad1acounter += 1
print(zad1acounter)

print("b)")
zad1bn = int(input("Podaj ilość liczb naturalnych: "))
zad1bcounter = 0
for zad1b in range (zad1bn):
    zad1bnn = int(input("Podaj liczbę naturalną: "))
    if zad1bn % 3 == 0 and zad1bn % 5 != 0:
        zad1bcounter += 1
print(zad1bcounter)
print("c)")
import math
zad1cn = int(input("Podaj ilość liczb naturalnych: "))

zad1ccounter = 0
for zad1c in range(zad1cn):
    zad1ca = int(input("Podaj liczbę naturalną: "))
    if math.sqrt(zad1ca) == int(math.sqrt(zad1ca)):
        zad1ccounter += 1
print(zad1ccounter)

print("d)")
