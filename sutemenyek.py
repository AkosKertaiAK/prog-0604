class Sutemeny:
    def __init__(self, nev: str, tipus: str, ar: int):
        self.nev = nev
        self.tipus = tipus
        self.ar = ar

sutemenyek = []

fajl = open("cuki.txt", "r", encoding="utf-8")
for sor in fajl:
    adatok = sor.strip().split(";")
    nev = adatok[0]
    tipus = adatok[1]
    ar = int(adatok[2])

    sutemeny = Sutemeny(nev, tipus, ar)
    sutemenyek.append(sutemeny)
fajl.close()

print("A cuki.txt-ben összesen", len(sutemenyek), "sütemény található.")

vegyes_osszeg = 0

for suti in sutemenyek:
    if suti.tipus == "vegyes":
        vegyes_osszeg += suti.ar

print("A vegyes sütemények összesen:", vegyes_osszeg, "Ft.")

fajl = open("akciosTortak.txt", "w", encoding="utf-8")
for suti in sutemenyek:
    if suti.tipus == "torta" and suti.ar < 10000:
        uj_ar = round(suti.ar * 0.9)
        fajl.write(suti.nev + uj_ar + "\n")
fajl.close()