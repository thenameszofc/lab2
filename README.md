# Boîte à outils Python

Lab 2 du cours *Introduction à Python*, sur les variables, les types et les conversions. Chaque fichier est un petit programme indépendant, à lancer avec `python nom_du_fichier.py`.

## calc.py

On entre deux nombres, puis on choisit autant d'opérations qu'on veut. L'historique s'affiche à la fin.

```text
a = 4,5
b = 2

a = 4.5   b = 2.0
[+] additionner   [-] soustraire   [*] multiplier   [/] diviser   [q] quitter
> *
4.5 * 2.0 = 9.0
```

## conversion.py

La lettre à la fin de la saisie indique l'unité : `C`, `F` ou `K`.

```text
Température : 77F
25.0°C = 77.0°F = 298.15K
À cette température, l'eau est liquide.
```

## texte.py

Compte les caractères, les mots et les voyelles, retourne le texte et cherche les palindromes.

```text
Écris un mot ou une phrase : Engage le jeu que je le gagne

Caractères : 29
Mots       : 7
Voyelles   : 12
Majuscules : ENGAGE LE JEU QUE JE LE GAGNE
Minuscules : engage le jeu que je le gagne
À l'envers : engag el ej euq uej el egagnE
C'est un palindrome !
```

## lab2_variables.py

Les étapes du lab, à partir de la fiche d'un film : les types `str`, `int`, `float` et `bool`, la conversion d'une saisie, et la différence entre un entier et une liste.

## Les pièges du lab

- `input()` renvoie toujours du texte, même si on tape un nombre.
- `int(3.99)` donne `3` : il coupe, il n'arrondit pas.
- `bool("False")` donne `True`, parce que le texte n'est pas vide.
