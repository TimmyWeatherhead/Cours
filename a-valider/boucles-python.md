---
titre: Les boucles en Python
tags: [python, algorithmique, boucles]
niveau: debutant
resume: Répéter une instruction avec for et while.
---

Une boucle répète des instructions. En Python il y a deux boucles : `for` et `while`.

## La boucle for

On l'utilise quand on connaît le nombre de tours.

```python
for i in range(5):
    print(i)
```

Ce programme affiche 0, 1, 2, 3 et 4.

## La boucle while

On l'utilise quand on répète tant qu'une condition est vraie.

```python
n = 1
while n < 100:
    n = n * 2
print(n)
```

Ce programme affiche 128.

## Exercice

Écrire une boucle qui calcule la somme des entiers de 1 à 10. Résultat attendu : 55.
