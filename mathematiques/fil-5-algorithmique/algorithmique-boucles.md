---
titre: Algorithmique et boucles : faire répéter la machine
niveau: debutant
tags: [seconde, algorithme, boucle, organigramme, condition, Python]
ordre: 2
resume: Quand on ne peut pas inverser une formule, on fait essayer la machine : la boucle transforme une résolution en une répétition de tests.
---

> **Fil rouge 5 (algorithmique & résolution)** · **Vient de** : [inverser les formules](equations-calcul-litteral.md) · **Sert à** : [dichotomie](dichotomie.md) (Tle), [moindres carrés](moindres-carres.md) (BUT)

# Ce que la notion représente

Au chapitre précédent, on inversait les formules à la main. Mais certaines équations **refusent de s'inverser proprement**. La parade : demander à la machine d'**essayer des valeurs**, vérifier, corriger, et recommencer. La boucle est ce moteur de répétition.

```mermaid
flowchart TD
    D["Départ : objectif, par ex. percer n trous"] --> T["Initialiser : compteur = 0"]
    T --> C{"compteur < n ?"}
    C -->|"oui"| A["Exécuter l'action<br/>(percer, mesurer, calculer)"]
    A --> I["compteur = compteur + 1"] --> C
    C -->|"non"| F["Fin : travail terminé"]
```

> **À retenir** : un algorithme = **séquence + condition + boucle**. Toute l'automatisation — du perçage au calcul numérique — tient dans ces trois briques. La boucle remplace l'intelligence par la répétition disciplinée.

# La structure

En Python, une boucle conditionnelle et une boucle comptée :

```python
# Boucle "tant que" : on ne sait pas d'avance combien de tours
x = 1.0
while x**3 < 20:                  # condition de continuation
    x = x + 0.01                  # on avance petit à petit
# x vaut environ 2,72 : premier essai tel que x³ ≥ 20

# Boucle "pour" : on connaît le nombre de tours
for i in range(n):                # i = 0, 1, ..., n-1
    percer(trou[i])
```

| Brique | Rôle | Exemple atelier |
|---|---|---|
| variable | mémoriser | compteur de pièces |
| condition | décider | "si la cote est hors tolérance…" |
| boucle `for` | répéter n fois | percer n trous |
| boucle `while` | répéter jusqu'à… | approcher une cible |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Inverser les formules<br/>(3ème)"] --> N["Boucles : essayer,<br/>tester, répéter (2nde)"] --> D["Dichotomie : la boucle<br/>qui divise par 2 (Tle)"]
    D --> M["Moindres carrés : la boucle<br/>qui ajuste (BUT)"]
    S["Statistiques (fil 4)<br/>moyennes, comptages"] --> N
```

Inverser une formule (précédent) est une résolution **exacte** ; la boucle est une résolution **approximative par essais**. Le chapitre dichotomie prendra la même boucle et la rendra maligne : au lieu d'avancer à petits pas, diviser l'intervalle par 2 à chaque tour. Le fil 4 rejoint ici : compter, accumuler, moyenner — ce sont des boucles.

# Exemple travaillé

**Perçage d'une platine.** Une platine reçoit 40 trous ; le cycle de perçage d'un trou dure 12 s, plus 3 s de déplacement entre trous.

```python
temps = 0
for i in range(40):
    temps = temps + 12 + 3     # perçage + déplacement
print(temps)                   # 600 s = 10 min
```

Le même résultat en formule fermée : $40 \times (12+3) = 600$ s. **L'algorithme et la formule donnent le même compte** — mais la boucle s'adapte tout de suite si le nombre de trous ou les temps varient trou par trou. C'est exactement le rôle de l'algorithme : généraliser ce que la formule fige.

# Pièges classiques

> **Piège classique** : la boucle infinie. Oublier d'incrémenter le compteur dans un `while` : la condition reste vraie pour toujours et le programme tourne sans fin. Toujours vérifier que **quelque chose change** à chaque tour pour faire sortir la condition. Autre cas : attendre une égalité presque exacte, comme `while abs(x**3 - 20) > 0.01` avec un pas de 0,01 : x³ saute de 19,90 à 20,12 et la condition ne devient jamais fausse.

> **Piège n°2** : la condition d'arrêt décalée d'un tour. `for i in range(40)` fait 40 tours (i = 0 à 39), pas 39 ni 41. Le fameux décalage "de 1" — tester avec n = 2 ou 3 avant de lancer sur 40.

> **Piège n°3** : accumuler au mauvais endroit. Initialiser `temps = 0` **dans** la boucle remet le compteur à zéro à chaque tour et perd tout : l'initialisation se fait **avant**, l'accumulation **dans**, la lecture **après**.

# Exercices corrigés

## Exercice 1 — Lire une boucle

Que vaut `s` après ce programme ?

```python
s = 0
for i in range(5):
    s = s + i
```

**Solution**

Les valeurs prises : i = 0, 1, 2, 3, 4. Donc s = 0+1+2+3+4 = **10**. Attention : `range(5)` commence à 0 — cinq termes, mais le premier est nul. C'est la somme des entiers de 0 à 4, pas de 1 à 5.

## Exercice 2 — Contrôle qualité (exercice pivot, lien fil 4)

**Énoncé.** Une série de pièces a ces cotes (mm) : 25,1 ; 24,9 ; 25,2 ; 24,8 ; 25,0. Tolérance : 25 ± 0,2.

1. Écrire l'algorithme (organigramme ou pseudo-code) qui compte les pièces conformes.
2. Donner le résultat et le taux de conformité.

**Solution**

1. Initialiser `conformes = 0` ; pour chaque cote c : si `24,8 ≤ c ≤ 25,2` alors `conformes = conformes + 1` ; à la fin, afficher `conformes` et le taux.
2. 25,1 ✓ ; 24,9 ✓ ; 25,2 ✓ (borne incluse !) ; 24,8 ✓ ; 25,0 ✓ → 5/5, taux 100 %. Si la borne avait été stricte (`<`), 25,2 et 24,8 sortaient : taux 60 %. Le choix des symboles `<` ou `≤` n'est pas un détail — c'est la définition du contrat qualité.

## Exercice 3 — La boucle qui cherche

**Énoncé.** On cherche un x tel que $x^2 = 10$, avec la boucle :

```python
x = 0
while x**2 < 10:
    x = x + 0.5
```

1. Quelle valeur finale de x ?
2. Pourquoi est-elle légèrement au-dessus de √10 ?

**Solution**

1. On avance de 0,5 en 0,5 tant que x² < 10 : la boucle sort au premier x avec x² ≥ 10, soit x = **3,5** (3,5² = 12,25 ≥ 10 ; 3,0² = 9 < 10).
2. Parce que la boucle **dépasse** : elle s'arrête après la première valeur qui dépasse la cible. Le pas de 0,5 donne une précision de ±0,5 au mieux. Raffiner le pas (0,1, puis 0,01) améliore la précision — ou mieux : diviser l'intervalle en deux à chaque tour. C'est exactement la dichotomie du prochain maillon.

# Ce qu'il faut retenir

- Algorithme = séquence + condition + boucle.
- `for` : nombre de tours connu ; `while` : condition d'arrêt.
- Initialiser avant, accumuler dedans, lire après.
- La boucle résout par essais ce que la formule inverse exactement.
- Image mentale : un ouvrier qui répète le même geste jusqu'à ce que la cible soit atteinte.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Répéter n fois une action | `for i in range(n)` | La structure |
| Répéter jusqu'à une cible | `while condition` | La structure |
| Compter des conformes | condition + compteur | Exercice 2 |
| Approcher une racine | `while` + pas fixe | Exercice 3 |
| Éviter la boucle infinie | faire varier la condition | Piège n°1 |

# Ressources et liens

- [Yvan Monka — Algorithmique et programmation](https://www.youtube.com/results?search_query=yvan+monka+algorithmique+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
