#1
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)
# n =1 total = 1 | n=2 total = 3 | n=3 total = 6
#2
n = 1
while n <= 3:
    n = n + 1
print("n à la sortie :", n)    
# n va toujours etre egale a 1
#3
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)
# 1 2 3 5 6 7
#4
while True:
    mot = input("Tapez un mot : ")
    if mot.lower() == "stop":
        break
    