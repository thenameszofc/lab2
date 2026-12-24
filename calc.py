try:
    a = float(input("a = ").replace(",", "."))
    b = float(input("b = ").replace(",", "."))
except ValueError:
    print("Il faut entrer deux nombres.")
    raise SystemExit

historique = []

while True:
    print()
    print(f"a = {a}   b = {b}")
    print("[+] additionner   [-] soustraire   [*] multiplier   [/] diviser   [q] quitter")
    choix = input("> ").strip().lower()

    if choix == "q":
        break
    elif choix == "+":
        resultat = a + b
    elif choix == "-":
        resultat = a - b
    elif choix == "*":
        resultat = a * b
    elif choix == "/" and b != 0:
        resultat = a / b
    elif choix == "/":
        print("On ne peut pas diviser par zéro.")
        continue
    else:
        print("Ce choix n'est pas dans le menu.")
        continue

    calcul = f"{a} {choix} {b} = {resultat}"
    print(calcul)
    historique.append(calcul)

print()
print(f"{len(historique)} calcul(s) effectué(s)")
for calcul in historique:
    print(" ", calcul)
