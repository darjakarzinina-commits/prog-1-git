#27/10/26

class kontakts:
    def __init__(self, vards, uzvards, talrunis):
        self.vards = vards
        self.uzvards = uzvards
        self.talrunis = talrunis

#Izveidot metodi paradit_informaciju()
    def paradit_inforamaciju(self):
     print("Vārds:",self.vards)
     print("Uzvards:",self.uzvards)
     print("Tālrunis:",self.talrunis)

#Izveidot metodi mainit_numuru()
    def mainit_numuru(self, jaunsTalrunis):
       self.talrunis = jaunsTalrunis


kontakts1 = kontakts("Sabīne","Bērziņa","20965723")
print(kontakts1.vards)
print(kontakts1.uzvards)
print(kontakts1.talrunis)

kontakts2 = kontakts("Nika","Auziņa","20320894")
print(kontakts1.vards)
print(kontakts1.uzvards)
print(kontakts1.talrunis)

kontakts1.talrunis = 26999999
print(kontakts1.vards, kontakts1.uzvards, kontakts1.talrunis)
print(kontakts2.vards, kontakts2.uzvards, kontakts2.talrunis)


kontakts1.paradit_inforamaciju()
kontakts2.paradit_inforamaciju()

kontakts2.mainit_numuru("23456079")
print(kontakts2.mainit_numuru)







        