#03.11

#izveido klasi BankasKonts, kurā definē īpašības.
class BankasKonts:
    def __init__(self,  ipasnieks,  numurs):
        self.ipasnieks = ipasnieks
        self.numurs = numurs
        self.atlikums = 0.0

    #Papildināt ar metodem
    #āizveido metode iemaksat(summa), kas palielina atlikums vērtību par norādīto summu.
    def iemaksat(self, summa):
        self.atlikums += summa
    #Jāizveido metode iznemt(summa), kas samazina atlikums vērtību par norādīto summu.
    def iznemt(self, summa):
        if summa < self.atlikums:
            print("Nepietiek līdzekļu kontā!")
        else:
            self.atlikums -= summa
    #Jāizveido metode paradit_info(), kas izvada konta informāciju saprotamā formā.
    def paradit_info(self):
        print("Īpašnieks:", self.ipasnieks)
        print("Numurs:", self.numurs)
        print("Atlikms:", self.atlikums)

    #Jāizveido metode uz_failu(), kas atgriež teksta rindu formātā ipasnieks;numurs;atlikums.
    def uz_failu(self):
        return self.ipasnieks, self.numurs, self.atlikums
        


#Kontu izveide
Konts1 = BankasKonts("Anna", "LV123BANK666")
print(Konts1.ipasnieks)
print(Konts1.numurs)
print(Konts1.atlikums)


mans_konts = BankasKonts("Jānis Bērziņš", "LV123BANK0001")
print(mans_konts.ipasnieks)
print(mans_konts.numurs)
print(mans_konts.atlikums)

#parāda konta informāciju
Konts1.paradit_info()
mans_konts.paradit_info()

#iemaksā 100 EUR
Konts1.iemaksat(100)
print("Pēc iemaksas jūsu atlikums:", Konts1.atlikums)

#izņem 30 EUR
Konts1.iznemt(30)
print("Pēc izņemšanas jūsu atlikums:", Konts1.atlikums)

#izvada uz_failu() rezultātu.
print(Konts1.uz_failu())





