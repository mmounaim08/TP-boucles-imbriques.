# Exercice 2 : Table de multiplication de 1 à 5
for i in range(1, 6):          # les lignes
    for j in range(1, 6):      # les colonnes
        print(f"{i * j:4}", end="")
    print()                    # retour à la ligne
