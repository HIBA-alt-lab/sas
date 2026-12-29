#bloc2_1
#pair ou impair

nombre = int(input("Entrez un nombre : "))
if nombre % 2 == 0:
    print (nombre, "le nombre est pair")
else:
    print (nombre, "le nombre est impair")
# bloc2_3
note = float(input("Entrez une note : "))   
if note >=14:
    print("bien") 
elif note >=10 :
    print("passable")   
else:
    print("non admis")     
# 16 donne passable donc en doit enverser les conditions
#bloc2_4
note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)