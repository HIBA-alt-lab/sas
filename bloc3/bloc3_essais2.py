#Somme de 1 à N
N = int(input("donnez n : "))
compteur = 1
somme = 0
while compteur <= N:
    somme = somme + compteur
    compteur = compteur + 1
print("La somme :", somme)
#Table de multiplication
nombre = int(input("Table de : "))
n=1
for n in range(1, 11):
    print(nombre, "x", n, "=", nombre*n)