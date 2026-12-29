try:
    price = int(input("Prix au compteur (0 plus): "))
    hour = int(input("Heure (0 à 23): "))
    result = 0
    if (hour < 0 or hour>23) or price < 0:
        print("erreur")
    elif hour >= 20 or hour < 6:
        print(f"À payer : {float(price*1.5):.2f}")
    else:
        print(f"À payer : {float(price):.2f}")
except:
    print("invalide input")