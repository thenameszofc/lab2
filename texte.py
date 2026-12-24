original = input("Écris un mot ou une phrase : ")

majuscules = original.upper()
minuscules = original.lower()
inverse = original[::-1]

voyelles = 0
for lettre in minuscules:
    if lettre in "aeiouyàâéèêëîïôùûü":
        voyelles += 1

print()
print("Caractères :", len(original))
print("Mots       :", len(original.split()))
print("Voyelles   :", voyelles)
print("Majuscules :", majuscules)
print("Minuscules :", minuscules)
print("À l'envers :", inverse)

compact = minuscules.replace(" ", "")
if compact and compact == compact[::-1]:
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")

print()
print("La variable original n'a pas changé :", original)
