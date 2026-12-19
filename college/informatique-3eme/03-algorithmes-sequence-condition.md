---
id: Timmy-NSI-3EM-ALG-003
titre: Algorithmes : séquence, condition et organigramme
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, algorithme, séquence, condition, si alors sinon, organigramme, pseudo-code]
ordre: 3
resume: Un algorithme est une suite finie d'instructions qui résout un problème. On l'écrit en pseudo-code ou en organigramme : des blocs (début/fin, action, test en losange). La condition « si … alors … sinon … » permet de choisir selon un test (capteur actif, carton présent). Exemple : allumer la lampe de la cellule si un carton est détecté.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [maths ch. 14 : algorithmique et programmation](../mathematiques-3eme/14-algorithmique-programmation.md) · **Sert à** : [boucles et variables](04-boucles-variables.md) → [Scratch vers Python](05-scratch-vers-python.md) → [objets programmables](08-objets-programmables-capteurs-actionneurs.md) (automate M221) · [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : séquence d'instructions, condition « si … alors »

# Ce que la notion représente

## Un algorithme, c'est une recette

Une **recette de cuisine** est un algorithme : une suite d'instructions (« casser les œufs », « chauffer 5 min ») que même un robot peut exécuter, sans réfléchir. En informatique, un **algorithme** est une suite finie d'instructions précises qui mènent d'un état initial à un résultat. Exemple : calculer le prix TTC d'un achat.

::: facile
Un **algorithme** = une suite finie d'instructions précises.
Exemple : prix à payer = prix sans taxe × 1,20.
:::

## La séquence

Les instructions s'exécutent **dans l'ordre**, une par une : c'est une **séquence**. Exemple : pour aller à l'automate de la cellule : 1. se lever, 2. marcher jusqu'à l'armoire, 3. ouvrir la porte. Changer l'ordre casse la recette.

## La condition : si … alors … sinon …

Souvent, il faut **choisir** selon une situation. La structure :

```
si <test> alors
    <instructions A>
sinon
    <instructions B>
fin si
```

Le **test** est une condition vraie ou fausse (oui/non) : « le capteur détecte un carton ? ». Si le test est vrai, on exécute A ; sinon B.

**Exemple (cellule de palettisation).** Si le capteur de fin de course détecte un carton, alors allumer la lampe verte ; sinon allumer la lampe rouge.

```mermaid
flowchart TB
    D(["Début"]) --> A["Lire le capteur<br/>fin de course"]
    A --> T{"Carton<br/>détecté ?"}
    T -->|"oui"| V["Allumer lampe verte"]
    T -->|"non"| R["Allumer lampe rouge"]
    V --> F(["Fin"])
    R --> F
```

## L'organigramme

On dessine l'algorithme en **organigramme** : des blocs reliés par des flèches — ovale pour début/fin, rectangle pour une action, **losange** pour un test (oui/non). C'est le même schéma que le mermaid ci-dessus, dessiné à la main.

::: facile
Organigramme : ovale = début/fin, rectangle = action, losange = test (oui/non).
La condition « si … alors … sinon … » choisit entre deux chemins.
:::

```mermaid
flowchart LR
    subgraph blocs["Les trois blocs"]
        O1(["Début / Fin"])
        R1["Action<br/>(rectangle)"]
        L1{"Test ?<br/>(losange)"}
    end
```

> **À retenir** : un algorithme se lit de haut en bas ; le losange teste une condition oui/non et oriente vers « alors » ou « sinon ».

# Les formules

## Structures de base (pseudo-code)

```
DEBUT
    instruction 1
    instruction 2
    ...
FIN
```

```
si <test> alors
    instruction A
sinon
    instruction B
fin si
```

```
prix_TTC ← prix_HT × 1,20
```

**Ce que cela représente.**

- **Données.** Un achat de pièces à prix HT = 50 € ; TVA 20 %.
- **Méthode.** prix_TTC ← 50 × 1,20.
- **Résultat.** prix_TTC = 60 €.
- **Interprétation.** La flèche ← signifie « prend la valeur » : la variable prix_TTC vaut maintenant 60.

| Symbole | Rôle | Exemple |
|---|---|---|
| ← | affectation (prend la valeur) | `prix_TTC ← 60` |
| = ou == | test d'égalité | `si capteur = 1` |
| ≠, <, >, ≤, ≥ | comparaisons | `si stock < 5` |

## Le regard du Système international

- En algorithmique, on compte en **unités abstraites** (instructions, opérations) ; les grandeurs réelles (€, s, m) gardent leurs unités SI (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Le nombre d'instructions d'un algorithme se compte ; il sert (chapitre 7) à comparer les algorithmes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Séquence<br/>(ordre des instructions)"] --> C["Condition<br/>si … alors … sinon"]
    C --> B["Boucle<br/>(répéter) — ch. 4"]
    B --> P["Programme Python<br/>(ch. 5)"]
    P --> M["Automate M221<br/>(ch. 8, technologie ch. 9)"]
```

Le [chapitre 14 de maths](../mathematiques-3eme/14-algorithmique-programmation.md) a posé les mêmes idées (séquence, condition) avec des exemples numériques. Ici, on les applique aux **capteurs de la cellule** : le test porte sur l'état d'un capteur (0/1).

# Exemple travaillé

**Quel est le prix TTC d'une pièce à 25 € HT avec une TVA de 20 % ? Écrire l'algorithme, l'organigramme, puis le calculer.**

**Étape 1, l'algorithme en pseudo-code.**

```
DEBUT
    prix_HT ← 25
    taux_TVA ← 20 / 100
    prix_TTC ← prix_HT × (1 + taux_TVA)
    afficher prix_TTC
FIN
```

**Étape 2, le calcul.** prix_TTC = 25 × (1 + 0,20) = 25 × 1,20 = **30 €**.

```python run
prix_HT = 25
taux = 20 / 100
prix_TTC = prix_HT * (1 + taux)
print(f"prix HT = {prix_HT} € ; TVA = {taux*100:.0f} % ; prix TTC = {prix_HT} × {1+taux} = {prix_TTC} €")
```

**Étape 3, avec une condition.** Si la commande dépasse 100 € TTC, une remise de 10 % est appliquée :

```
DEBUT
    prix_HT ← 90
    prix_TTC ← prix_HT × 1,20        ← 108 €
    si prix_TTC > 100 alors
        prix_TTC ← prix_TTC × 0,90   ← remise 10 %
    fin si
    afficher prix_TTC
FIN
```

```python run
prix_HT = 90
prix_TTC = prix_HT * 1.20
if prix_TTC > 100:
    prix_TTC = prix_TTC * 0.90
    print(f"{90} € HT -> {90*1.2} € TTC > 100 -> remise 10 % -> {prix_TTC} €")
else:
    print(f"{prix_TTC} € TTC, pas de remise")
```

![Organigramme : prix_HT = 90 → prix_TTC = 108 → test "prix_TTC > 100 ?" → oui → × 0,90 → 97,20 €](img/algo-exemple-prix.svg)

**Sur le graphe.** Le losange teste 108 > 100 : oui, on passe par la remise ; le résultat final est 97,20 €.

**Étape 4, interpréter.** La condition a changé le résultat : sans elle, on aurait facturé 108 € au lieu de 97,20 €.

# Pièges classiques

> **Piège 1** : inverser alors et sinon. « Si carton détecté alors lampe rouge » allume le mauvais voyant **Détection :** le test vrai déclenche le bloc « alors ».

> **Piège 2** : oublier le sinon (ou le fin si). Un « si » sans « fin si » ne se comprend pas pour l'ordinateur **Détection :** chaque si a son fin si.

> **Piège 3** : confondre = (affectation) et == (test). `prix ← 5` donne la valeur 5 ; `si prix == 5` teste **Détection :** dans un test, c'est l'égalité qui compte.

> **Piège 4** : un test qui n'est pas oui/non. « si prix » tout court n'a pas de sens : il faut une comparaison (`si prix > 100`) **Détection :** un test se termine toujours par une comparaison ou un booléen.

> **Piège 5** : exécuter dans le désordre. Un algorithme se lit de haut en bas, sans sauter **Détection :** lire chaque ligne dans l'ordre, comme une recette.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Lire un algorithme (×1)

```
DEBUT
    a ← 7
    b ← 3
    c ← a × b
    afficher c
FIN
```

Quelle valeur est affichée ?

**Solution.** c = 7 × 3 = 21. La console affiche **21**.

::: demonstration

**Données.** Les instructions dans l'ordre.

**On cherche.** La valeur affichée.

**Raisonnement.** On exécute ligne par ligne (table de traçage) : a = 7, b = 3, c = a × b = 21.

**Conclusion.** L'algorithme affiche 21 ✓.

:::

```python run
a, b = 7, 3
c = a * b
print("a =", a, "; b =", b, "; c = a × b =", c)
```

## Exercice 2 — Table de traçage avec condition (×2)

```
DEBUT
    note ← 14
    si note ≥ 10 alors
        mention ← "Admis"
    sinon
        mention ← "Refusé"
    fin si
    afficher mention
FIN
```

Quelle mention pour note = 14 ? Et pour note = 8 ?

**Solution.** 14 ≥ 10 : « **Admis** ». 8 < 10 : « **Refusé** ».

::: demonstration

**Données.** `note`, test `note ≥ 10`.

**On cherche.** La mention.

**Raisonnement.** Le test est vrai si note ≥ 10 (vrai/faux). Si vrai → « Admis », sinon → « Refusé ».

**Conclusion.** La condition produit exactement deux résultats possibles ✓.

:::

```python run
def mention(note):
    return "Admis" if note >= 10 else "Refusé"
for n in (14, 8):
    print(f"note = {n} -> {mention(n)}")
```

## Exercice 3 — Le bon voyant de la cellule (×3)

La cellule de palettisation a un capteur de présence carton (1 = carton présent). Écrire en pseudo-code : si le capteur vaut 1, allumer la lampe verte et démarrer le tapis ; sinon allumer la lampe rouge.

**Solution.**

```
DEBUT
    lire capteur
    si capteur == 1 alors
        lampe_verte ← 1
        lampe_rouge ← 0
        tapis ← 1
    sinon
        lampe_verte ← 0
        lampe_rouge ← 1
        tapis ← 0
    fin si
FIN
```

::: demonstration

**Données.** capteur ∈ {0, 1}.

**On cherche.** Les états des actionneurs.

**Raisonnement.** Test binaire : capteur == 1 (vrai) → vert + tapis ; sinon → rouge, tapis arrêté.

**Conclusion.** Deux chemins possibles, exclusifs ✓.

:::

```python run
def voyants(capteur):
    if capteur == 1:
        return "vert=1, rouge=0, tapis=1"
    return "vert=0, rouge=1, tapis=0"
for c in (1, 0):
    print(f"capteur = {c} -> {voyants(c)}")
```

![Organigramme : capteur ? → oui : lampe verte + tapis ; non : lampe rouge](img/algo-ex3-voyant.svg)

**Sur le graphe.** Le losange « capteur == 1 ? » oriente vers le bon bloc.

## Exercice 4 — Seuil de réapprovisionnement (×4, exercice pivot : logistique)

Dans le stock de cartons de la cellule, un capteur compte les cartons restants. Si le stock passe sous 20 cartons, commander 100 cartons.

1. Écrire l'algorithme en pseudo-code.
2. Table de traçage pour stock = 50, puis stock = 12.
3. Ajouter une condition : si stock < 5, arrêter la production (sécurité).

**Solution.**

1. 
```
DEBUT
    lire stock
    si stock < 20 alors
        commander 100
    fin si
    si stock < 5 alors
        arret_production ← 1
    fin si
FIN
```
2. stock = 50 : 50 < 20 est faux → pas de commande ; 50 < 5 faux → production normale. stock = 12 : 12 < 20 vrai → commande de 100 ; 12 < 5 faux → production continue.
3. Voir ci-dessus (deux tests indépendants).

::: demonstration

**Données.** stock entier, seuils 20 et 5.

**On cherche.** Les actions déclenchées.

**Raisonnement.** Deux tests indépendants : `stock < 20` déclenche la commande ; `stock < 5` déclenche l'arrêt. Un stock de 3 déclenche les deux.

**Conclusion.** Les conditions s'évaluent une par une, dans l'ordre ✓.

:::

```python run
def gestion(stock):
    actions = []
    if stock < 20:
        actions.append("commander 100")
    if stock < 5:
        actions.append("ARRÊT production")
    return actions or ["rien"]
for s in (50, 12, 3):
    print(f"stock = {s} -> {gestion(s)}")
```

## Exercice 5 — Algorithme avec plusieurs conditions en lettres (×5, synthèse)

On veut un algorithme qui calcule le prix TTC d'un achat de $n$ pièces à $p$ € HT l'unité, TVA 20 %, avec remise de 10 % si le total TTC dépasse 100 €.

1. Écrire l'algorithme en pseudo-code.
2. Exécuter à la main pour n = 3, p = 25 €.
3. Généraliser : donner la formule du prix final en fonction de n et p (deux cas).

**Solution.**

1. 
```
DEBUT
    lire n, p
    total_TTC ← n × p × 1,20
    si total_TTC > 100 alors
        total_TTC ← total_TTC × 0,90
    fin si
    afficher total_TTC
FIN
```
2. n = 3, p = 25 : total_TTC = 3 × 25 × 1,20 = 90 € ; 90 ≤ 100 → pas de remise → **90 €**.
3. Deux cas : si $1{,}20\,n\,p \leq 100$, prix = $1{,}20\,n\,p$ ; sinon prix = $0,90 \times 1{,}20\,n\,p = 1{,}08\,n\,p$.

::: demonstration

**Théorème.** Le prix final vaut :

$$P = \begin{cases} 1{,}20\,n\,p & \text{si } 1{,}20\,n\,p \leq 100 \\ 1{,}08\,n\,p & \text{si } 1{,}20\,n\,p > 100 \end{cases}$$

**Démonstration.** total_TTC = $n\,p \times 1{,}20$. Le test compare ce total à 100. Si vrai, on multiplie par 0,90 : $0{,}90 \times 1{,}20 = 1{,}08$. **Analyse d'unités** : n sans unité, p en €, donc P en € ✓.

:::

```python run
def prix_final(n, p):
    t = n * p * 1.20
    return t * 0.90 if t > 100 else t
for n, p in ((3, 25), (10, 25)):
    print(f"n = {n}, p = {p} € -> {prix_final(n, p):.2f} €")
```

# Ce qu'il faut retenir

- Un **algorithme** = suite finie d'instructions, exécutées **dans l'ordre** (séquence).
- La **condition** : `si <test> alors … sinon … fin si` ; le test est vrai/faux.
- L'**organigramme** : ovale (début/fin), rectangle (action), losange (test oui/non).
- Affectation : `variable ← valeur` ; test d'égalité : `==`.
- Application : les voyants et le tapis de la cellule de palettisation réagissent aux capteurs.
- Image mentale : une recette de cuisine avec un embranchement « selon le goût, saler ou sucrer ».

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Exécuter dans l'ordre | séquence d'instructions | Exercice 1 |
| Choisir un chemin | `si … alors … sinon … fin si` | Exercices 2-3 |
| Dessiner l'algorithme | organigramme (ovale, rectangle, losange) | Exemple travaillé |
| Donner une valeur à une variable | `←` | Les formules |
| Tester | comparaison (==, <, >, ≥…) | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [YouTube — algorithmes, si alors sinon, organigramme, collège](https://www.youtube.com/results?search_query=algorithme+si+alors+sinon+organigramme+coll%C3%A8ge)
- [Algorithmique et programmation (maths 3e, ch. 14)](../mathematiques-3eme/14-algorithmique-programmation.md)
- [Programmation et robotique (technologie 3e, ch. 9)](../technologie-3eme/09-programmation-robotique.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
