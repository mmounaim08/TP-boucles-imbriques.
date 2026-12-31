# Exercice 1 : Nombres parfaits
# Un nombre parfait est égal à la somme de ses diviseurs (sans lui-même)

# Question 1 : tester un nombre
n = int(input("Entrez un entier positif : "))
somme = 0
for d in range(1, n):
    if n % d == 0:
        somme += d

if n > 0 and somme == n:
    print(n, "est un nombre parfait")
else:
    print(n, "n'est pas un nombre parfait")

# Question 2 : tous les nombres parfaits entre 1 et N
N = int(input("Entrez N : "))
print("Nombres parfaits entre 1 et", N, ":")
for nombre in range(1, N + 1):
    somme = 0
    for d in range(1, nombre):
        if nombre % d == 0:
            somme += d
    if somme == nombre:
        print(nombre)
