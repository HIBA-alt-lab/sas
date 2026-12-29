#Ticket de caisse

article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantite : "))
remise = float(input("Remise en % : "))
total = prix * quantite
remise_montant = total * remise / 100
montant_final = total - remise_montant
print (quantite, "x", article) 
print ("Total :", f"{total:.2f}", "DH")
print ("Remise :", f"{remise_montant:.2f}", "DH")
print ("Montant final :", f"{montant_final:.2f}", "DH")

#Bonus, au choix
#Bonus : une durée en secondes. 
D_secondes = float(input("Duree en secondes : "))

D_heures = D_secondes // 3600
D_minutes = (D_secondes % 3600) // 60
D_secondes = D_secondes % 60

print ("Duree :", f"{D_heures:.0f}", "h", f"{D_minutes:.0f}", "min", f"{D_secondes:.0f}", "s")

#Bonus : Rendre la monnaie
montant_a_rendre = float(input("Montant a rendre:"))
b_50 = montant_a_rendre // 50
montant_a_rendre = montant_a_rendre % 50
b_20 = montant_a_rendre // 20
montant_a_rendre = montant_a_rendre % 20
p_10 = montant_a_rendre // 10
montant_a_rendre = montant_a_rendre % 10
p_5 = montant_a_rendre // 5
montant_a_rendre = montant_a_rendre % 5
p_2 = montant_a_rendre // 2
montant_a_rendre = montant_a_rendre % 2
p_1 = montant_a_rendre

print ("Billets de 50 : ", b_50)
print ("Billets de 20 : ", b_20)
print ("Pieces de 10 : ", p_10)
print ("Pieces de 5 : ", p_5)
print ("Pièces de 2 : ", p_2)
print ("Pièces de 1 : ", p_1)