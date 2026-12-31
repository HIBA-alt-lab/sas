# Factorielle et carré parfait
def factorielle(n):
    resultat = 1
    i = 1
    while i <= n :
        resultat = resultat * i
        i = i + 1
    return resultat
print(factorielle(0))
def est_carre_parfait(nombre):
    i = 1
    while i * i <= nombre:
        if i * i == nombre:
            return True
        i = i + 1
    return False    
print(est_carre_parfait(49))
print(est_carre_parfait(50))

#Bonus : Nombres premiers
