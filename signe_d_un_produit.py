n1=float(input("premier nombre :"))
n2=float(input("Deuxième nombre :"))
if n1 == 0 or n2 == 0:
    print("Produit nul")
elif n1 < 0 and n2 < 0 or n1>0 and n2 > 0:
    print("Produit positive")
else:
    print("Produit négatif")
    