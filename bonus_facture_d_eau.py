volum = float(input("Volume en m³ : "))

if volum < 0:
	print("Erreur : le volum ne peut pas être négatif.")
else:
	first_phase = min(volum, 6)
	second_phase = min(max(volum - 6, 0), 14)
	res = max(volum - 20, 0)
	prix = first_phase * 2 + second_phase * 5 + res * 8
	print(f"À payer : {prix:.2f} DH")
