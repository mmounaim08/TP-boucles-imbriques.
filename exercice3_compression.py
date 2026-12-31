# Exercice 3 : Compression de caractères (Run-Length Encoding)
chaine = input("Entrez une chaîne : ")
resultat = ""
i = 0

while i < len(chaine):
    compteur = 1
    # compter les caractères identiques qui se suivent
    while i + compteur < len(chaine) and chaine[i + compteur] == chaine[i]:
        compteur += 1
    resultat += chaine[i] + str(compteur)
    i += compteur

print("Résultat :", resultat)
