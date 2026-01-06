import random

def randomszamok():
    i=0
    szamok=[]
    print("II/A, B, C:")
    while i<5:
        szam=random.randint(10,20)
        szamok.append(szam)
        if i==0:
            print(f"\t{szam}", end="-")
        elif i==4:
            print(f"{szam}")
        else:
            print(f"{szam}", end="-")
        i+=1
    return szamok

def kisebb(szamok):
    kisebb=0
    cv=1
    while cv<len(szamok):
        if szamok[cv]<szamok[cv-1]:
            kisebb+=1
        cv+=1
    return kisebb

def konzolba_ir(kisebb):
    print("II/D, E:")
    print(f"\tKisebb számok száma: {kisebb}")
    return kisebb

def fajlba_ir(kisebb):
    file=open("vegeredmeny.txt", "w", encoding="UTF-8")
    file.write(f"II/F:\n\tKisebb számok száma: {kisebb}")