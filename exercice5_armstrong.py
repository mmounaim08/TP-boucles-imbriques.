# Exercice 5 : Nombres d'Armstrong

# Question 3 : tester un nombre
n = int(input("Entrez un entier positif : "))
puissance = len(str(n))
somme = 0
for chiffre in str(n):
    somme += int(chiffre) ** puissance

if somme == n:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")

# Question 4 : tous les nombres d'Armstrong entre 1 et N
N = int(input("Entrez N : "))
print("Nombres d'Armstrong entre 1 et", N, ":")
for nombre in range(1, N + 1):
    puissance = len(str(nombre))
    somme = 0
    for chiffre in str(nombre):
        somme += int(chiffre) ** puissance
    if somme == nombre:
        print(nombre)
