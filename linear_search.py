#01/12

def linear_search(saraksts, meklejamais):
    salidzinajums = 0 
    #Parbauda katru elementu pec kartas
    for i in range(len(saraksts)):
        salidzinajums += 1
        if saraksts[i] == meklejamais:
            print(f"salidzinājums: {salidzinajums}")
            return i #atrasts
        print(f"salidzinājums: {salidzinajums}")
    return -1 #nav atrasts
      
    
saraksts = ["Anna","Jānis","Līga","Māris","Pēteris"]
rezultats = linear_search(saraksts,"Līga")

if rezultats != -1:
    print(f"atrasts skolēns! Indeks: {rezultats}")
else:
    print("nav atrasts skolēns!")
    
    
rezultats = linear_search(saraksts,"Anna")

if rezultats != -1:
    print(f"atrasts skolēns! Indeks: {rezultats}")
else:
    print("nav atrasts skolēns!")
    
