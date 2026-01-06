class Rendeles:

    def __init__(self, szam, cikkszam, mennyiseg):
        self.szam=szam
        self.cikkszam=cikkszam
        self.mennyiseg=mennyiseg

    def __str__(self):
        return f"{self.szam} {self.cikkszam} {self.mennyiseg}"