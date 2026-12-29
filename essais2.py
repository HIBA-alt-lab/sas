#Se présenter
prenom = input("Prénom : ")
age = int(input("Âge : "))
print("Bonjour", prenom, " tu as", age, "ans.")

#Distance entre deux points
import math
x1 = float(input(" x1 : "))
y1 = float(input(" y1 : "))
x2 = float(input(" x2 : "))
y2 = float(input(" y2 : "))
distance = math.hypot((x2 - x1)**2 + (y2 - y1)**2)
print("Distance :", f"{distance:.2f}")