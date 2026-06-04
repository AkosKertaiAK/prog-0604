szam = int(input("Kérek egy egyjegyű pozitív számot (0-9): "))

while szam < 0 or szam > 9:
    szam = int(input("Kérek egy egyjegyű pozitív számot (0-9): "))

print("Az ellenőrzött bekérés sikeres!")

if szam % 2 == 0:
    print("A bekért szám", szam ,"páros.")
else:
    print("A bekért szám", szam ,"páratlan.")