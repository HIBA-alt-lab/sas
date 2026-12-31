#Le taxi en fonction
def prix_course(compteur, heure):
    if heure >= 20 or heure < 6:
        compteur = compteur * 1.5
        return compteur
    else:
        return compteur
assert prix_course(10, 19) == 10    
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15
print(prix_course(18, 19)) 

#Renvoyer deux valeurs

def calculation(a, b):
    somme = a + b 
    difference = a-b 
    return somme, difference 
print(calculation(12, 5))