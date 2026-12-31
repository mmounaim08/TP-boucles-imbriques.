# Exercice 4 : Recherche de sous-chaîne (sans l'opérateur "in")
chaine = input("Entrez la chaîne principale : ")
motif = input("Entrez le motif : ")
trouve = False
i = 0

while i <= len(chaine) - len(motif):
    j = 0
    while j < len(motif) and chaine[i + j] == motif[j]:
        j += 1
    if j == len(motif):        # tout le motif correspond
        print("Motif trouvé à l'indice", i)
        trouve = True
    i += 1

if not trouve:
    print("Motif non trouvé")
