#08/12


#Jaizveido funkcija def bubble_sort(saraksts).

def bubble_sort(saraksts):
    #Jānoska saraksta garums, izmantojot len(saraksts.)
    sarakstaGarums = len(saraksts) #elementu skaits

    salidzinajumi = 0
    apmainas = 0
 #Jāizveido divi cikli: ārejais cikls atkārto pārbaudi,
    for sarakstaElements in range(sarakstaGarums):

        #jāizveido optimizācija - ja vienā pilnā ciklā nenotiek neviena apmaiņa, algoritms jāpartrauc.
        notikaApmaina = False

        #Iekšējais cikls salīdzina blakus esošos elementus
        for salidzinamaisElements in range(sarakstaGarums - sarakstaElements-1):

            #Jāsaskaita un jāizvada  veikto salīdzinājumu skaits.
            salidzinajumi+=1

            if saraksts[salidzinamaisElements] > saraksts[salidzinamaisElements+1]: #salidzinamaisElements+1 - blakus elementu
                #Ja no diviem elementiem elements pa kreisi ir lielāks nekā elements pa labi,
                #tie jāapmaina vietām (nedrīkst izmantot sort() vai sorted())
                saraksts[salidzinamaisElements], saraksts[salidzinamaisElements+1] = saraksts[salidzinamaisElements+1],saraksts[salidzinamaisElements]
                #jāsaskaita un jāizvada veikto apmaiņu skaits.
                apmainas += 1
                notikaApmaina = True 

        if not notikaApmaina:
            break     
                                                                                                                                                              
    print("Sakārtotais rezultāts: ", saraksts)                    
    print("Salīdzinājumu skaits: ", salidzinajumi)
    print("Apmaiņu skaits:", apmainas)

points = [78,45,92,60,85]
bubble_sort(points)

parbaudes = [
   [],
   [1],
   [5, 5, 5],
   [1, 2, 3, 4],
   [9, 7, 5, 3, 1]
]

for parbaude in parbaudes:
   print("\n Sākotnejais saraksts:", parbaude)
   bubble_sort(parbaude)
