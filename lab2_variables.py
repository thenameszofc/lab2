titre = "Interstellar"
annee = 2014
note = 8.7
deja_vu = True

print("--- Les quatre types de base ---")
for valeur in (titre, annee, note, deja_vu):
    print(f"{str(valeur):<14}{type(valeur)}")

print()
print("--- Convertir une saisie ---")
saisie = input("En quelle année es-tu né(e) ? ")
print(f"Avant : {saisie!r} est de type {type(saisie).__name__}")
try:
    naissance: int = int(saisie)
    print(f"Après : {naissance!r} est de type {type(naissance).__name__}")
    print(f"Écart avec la sortie de {titre} : {abs(annee - naissance)} an(s)")
except ValueError:
    print("Ce n'est pas une année valide.")

print()
print("--- Réaffecter ou modifier ---")
spectateurs = 10
avant = id(spectateurs)
spectateurs += 5
print(f"int  : {spectateurs}, même objet : {avant == id(spectateurs)}")

films = ["Dune", "Matrix"]
avant = id(films)
films.append(titre)
print(f"list : {films}, même objet : {avant == id(films)}")

print()
print("--- Conversions à connaître ---")
print("int(3.99)     =", int(3.99))
print("round(3.99)   =", round(3.99))
print("float('7.5')  =", float("7.5"))
print("str(1234)     =", repr(str(1234)))
print("bool('False') =", bool("False"))
print("bool('')      =", bool(""))
print("isinstance(note, float) =", isinstance(note, float))
