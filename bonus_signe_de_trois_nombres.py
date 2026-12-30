a = float(input("a : "))
b = float(input("b : "))
c = float(input("c : "))

if a == 0 or b == 0 or c == 0:
    print("nul")
else:
    negatives = sum(num < 0 for num in (a, b, c))
    if negatives % 2 == 0:
        print("positif")
    else:
        print("négatif")