#Le nombre mystère
nombre_mystere = 37
n=0
while True:
    nombre = int(input("Ton nombre : "))
    n = n + 1
    if nombre< nombre_mystere:
        print("trop petit")
    elif nombre> nombre_mystere:
        print("trop grand")
    else:
        print("Bravo, trouvé en", n, "essais")
        break
#Bonus : Sapin
etoiles = int(input("Hauteur :"))    
n=1
espase = etoiles - 1 
while n <= etoiles:
    print(" " * espase + "*" * (2*n -1)  )
    espase = espase - 1
    n = n + 1
#Bonus : Suite de Syracuse 