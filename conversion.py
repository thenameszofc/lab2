print("Exemples de saisie : 25C, 77F, 300K (sans lettre = Celsius)")
saisie = input("Température : ").strip().upper().replace(",", ".")

unite = "C"
if saisie.endswith(("C", "F", "K")):
    unite = saisie[-1]
    saisie = saisie[:-1]

try:
    valeur = float(saisie)
except ValueError:
    print("Je n'ai pas compris cette température.")
    raise SystemExit

if unite == "C":
    celsius = valeur
elif unite == "F":
    celsius = (valeur - 32) * 5 / 9
else:
    celsius = valeur - 273.15

fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15

print(f"{celsius:.1f}°C = {fahrenheit:.1f}°F = {kelvin:.2f}K")

if kelvin < 0:
    print("Cette température n'existe pas : elle est sous le zéro absolu.")
elif celsius <= 0:
    print("À cette température, l'eau est gelée.")
elif celsius < 100:
    print("À cette température, l'eau est liquide.")
else:
    print("À cette température, l'eau est de la vapeur.")
