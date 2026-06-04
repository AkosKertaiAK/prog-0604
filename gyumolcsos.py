import random

def jotermes(db):
    return db >= 5

gyumolcsfak=["almafa","szilvafa","eperfa","körtefa","barackfa","cseresznyefa"]

gyumolcsfak.append("diófa")

osszes_termes = 0
jo_termesu_fak = 0

for fa in gyumolcsfak:
    termes = random.randint(0,10)
    print(fa, "-", termes, "db termés")
    osszes_termes += termes

    if jotermes(termes):
        jo_termesu_fak += 1

        atlag = osszes_termes / len(gyumolcsfak)

print("Összesen", round(osszes_termes), "db termés volt a kertben.")
print("Átlagosan", round(atlag), "db termés volt a fákon.")
print("A kertben", round(jo_termesu_fak), "db fa volt, ami elegendő (jó) termést hozott.")
