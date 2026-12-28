#bloc 1
#1
#int = 12
float = 12.5
str = "12"
print(type(12))
print(type(12.5))
print(type("12"))
#2
a = input("donner moi un nombre: ")
print(a * 2)
# il donne le double du nombre mais sous forme de string
nombre = int(input("donner moi un nombre: "))
print(nombre * 2)
#3
a = 1
b = 2
print(a, "et", b)
a, b = b, a
print(a, "et", b)