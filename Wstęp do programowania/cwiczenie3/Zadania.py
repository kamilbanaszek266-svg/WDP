print("Zadanie 1")

print("a)")
zad1asuma = 0
for zad1ai in range(2,102,2):
    zad1asuma += zad1ai
print(f"Suma wszystkich liczb parzystych od 2 do 100 włącznie wynosi: {zad1asuma}")

print("b)")
zad1bsuma = 0
for zad1bi in range(1,102,1):
    zad1bsuma += zad1bi ** 2
print(f"Suma wszystkich kwadratów od 2 do 100 włącznie wynosi: {zad1bsuma}")

print("c)")
zad1csuma = 0
for zad1ci in range(1,64):
    zad1csuma += 2 ** zad1ci
print(f"Suma potęg liczby 2 dla wykładników od 1 do 63 wynosi: {zad1csuma}")

print("Zadanie 2")

for zad2i in range(1,21):
    print(f"Pudełko nr: {zad2i}")

print("Zadanie 3")

zad3liczb_rz = int(input("Wprowadź liczbę rzędów: "))
for zad3i in range(1, zad3liczb_rz + 1 ):
    zad3liczbakrzesel = int(input(f"Podaj liczbę w rzędzie {zad3i}: "))
    print(f"Rząd {zad3i}: {zad3liczbakrzesel} krzeseł.")

print("Zadanie 4")
zad4godz = 7
zad4temp = 10
for zad4i in range(1, 8, 1):
    zad4godz += 1
    zad4temp += 2
    print(f"{zad4godz}:00 - {zad4temp} stopni.")

print("Zadanie 5")
a = int(input("Wprowadź liczbę całkowitą a: "))
b = int(input("Wprowadź liczbę całkowitą b: "))
suma = 0
a = a + 1 - (a % 2)
for zad5i in range(a,b+1,2):
    suma += zad5i
print(f"Suma liczb nieparzystych z zakresu {a} oraz {b} włącznie wynosi: {suma}")

print("Zadanie 7")
print("a)")

print("b)")

print("c)")

print("d)")
zad7n = int(input("Wpisz liczbę: "))
suma = 0
for zad7 in range(1, zad7n + 1):
    zad7d = float(input("Wpisz liczbę rzeczywistą: "))
    suma += zad7d * (-1)**(zad7+1)
print(suma)