from Rendelesek import Rendeles

def beolvas():

    rendelesek=[]

    file=open("rendeles.txt", "r")
    file.readline()
    sorok=file.readlines()
    file.close()
    for sor in sorok:
        soradatok=sor.split("-")
        rendelesek.append(Rendeles(soradatok[0],soradatok[1],soradatok[2]))
    return rendelesek

def rendelesekszama(rendelesek):
    print("III/A, B:")
    print(f"\tA rendelési tételek száma: {len(rendelesek)}.")

def bgnullaegy(rendelesek):
    bg=0
    for rendeles in rendelesek:
        if rendeles.cikkszam == "BG01":
            bg+=1
    print("III/C:")
    print(f"\tA „BG01”  típushoz tartozó megrendelések összes mennyisége: {bg}.")

def legnagyobb(rendelesek):
    highest=rendelesek[0].mennyiseg
    current=0
    for rendeles in rendelesek:
        current=rendeles.mennyiseg
        if current>highest:
            highest==current
    print("III/D:")
    print(f"A legnagyobb mennyiségű rendelési tételhez tartozó rendelési szám: {}.")