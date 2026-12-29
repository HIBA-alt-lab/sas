#course en taxi 
prix = float(input("Prix au compteur : "))
heur = int(input("Heure (0 à 23) : ")) 
if prix < 0 or heur < 0 or heur > 24 :
    print("le prix oubien l'heure est incorrect")
else:
    if heur >= 20 or heur < 6 :
        prix = prix * 1.5
    print("a peyer : ", prix, "dh")     

# signe d'un produit
n1 = int(input("Premier nombre : "))       
n2 = int(input("Deuxième nombre : "))
if n1 == 0 or n2 == 0 :
    print("le produit est nul")
elif n1 > 0 and n2 > 0 or n1 < 0 and n2 < 0 :
    print("le produit est positif")
else:
    print("le produit est negatif")
     
  

