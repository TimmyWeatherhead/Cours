---
id: Timmy-NSI-3EM-OBJ-008
titre: Programmer un objet : capteurs et actionneurs
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, objet programmable, capteur, actionneur, boucle ouverte, boucle fermée, automate, M221, robot]
ordre: 8
resume: Un objet programmable reçoit des informations de capteurs, décide avec un programme, et agit via des actionneurs. En boucle ouverte, l'action ne dépend pas du résultat ; en boucle fermée (asservissement), un capteur mesure le résultat et corrige. Exemple : le robot à ventouses de la cellule de palettisation, piloté par l'automate M221.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [Scratch vers Python](05-scratch-vers-python.md), [recherche et tri](07-recherche-tri-algorithmes.md) · **Sert à** : [réseaux et objets connectés](09-reseaux-web-objets-communicants.md) → automatismes (1re STI2D, Grafcet) · [chaîne d'information](../technologie-3eme/03-chaine-information.md), [programmation et robotique](../technologie-3eme/09-programmation-robotique.md) (technologie)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · chaîne d'information et programmation : capteurs, microcontrôleur, actionneurs, entrées et sorties d'un programme

# Ce que la notion représente

## La boucle d'un objet programmable

Tout objet programmable suit le même schéma (comme la [chaîne d'information](../technologie-3eme/03-chaine-information.md)) :

```mermaid
flowchart LR
    C["Capteurs<br/>(fin de course, vacuostat,<br/>inductif)"] --> P["Programme<br/>(automate M221,<br/>conditions, boucles)"]
    P --> A["Actionneurs<br/>(moteur, vérin,<br/>ventouse, lampe)"]
    A --> M["Monde réel<br/>(cartons, tapis)"]
    M --> C
```

**Capteur** : il transforme une grandeur physique en signal électrique (0/1 pour un TOR, valeur pour un analogique). **Actionneur** : il transforme le signal en action (mouvement, lumière, son).

## Boucle ouverte et boucle fermée

- **Boucle ouverte** : on agit sans vérifier le résultat. « Allumer la lampe 5 s » : la lampe s'allume, peu importe.
- **Boucle fermée (asservissement)** : un capteur mesure le résultat et le programme corrige. « Tant que la ventouse ne tient pas le carton (vacuostat), augmenter la dépression. » La boucle fermée rend l'objet **robuste** aux perturbations.

::: facile
**Capteur** = yeux/oreilles de l'objet (entrée). **Actionneur** = mains/pieds (sortie).
**Boucle ouverte** : j'agis, je ne vérifie pas.
**Boucle fermée** : je mesure le résultat et je corrige.
:::

## Exemple : le robot à ventouses de la cellule

L'automate Schneider M221 de la cellule de palettisation exécute en boucle :

```python run
# simulation de l'automate (fonctions remplacées par des lectures de capteurs)
capteurs = [1] * 12          # 12 cartons détectés à la suite
vacuostat_ok = True         # dépression atteinte
compteur_couche = 0
for carton in capteurs:
    if carton == 1:                       # attendre_capteur_fin_de_course()
        pass                              # activer_ventouse()
        if vacuostat_ok:                  # attendre_vacuostat_ok() : boucle fermée
            pass                          # deplacer_vers_palette() ; desactiver_ventouse()
            compteur_couche += 1
print("couche terminée :", compteur_couche, "cartons")
```

La ligne `attendre_vacuostat_ok()` est la **boucle fermée** : si la ventouse ne tient pas (fuite), le programme attend/réessaie au lieu de lâcher le carton.

> **À retenir** : capteur → programme → actionneur ; la boucle fermée mesure le résultat avec un capteur et corrige.

# Les formules

## Programme embarqué type

```
DEBUT
    initialiser les entrées/sorties
    répéter indéfiniment
        lire les capteurs
        si <condition> alors <action>
        mettre à jour les actionneurs
    fin répéter
FIN
```

**Ce que cela représente.**

- **Données.** Capteur fin de course (TOR, 0/1), vacuostat (TOR), moteur de tapis (marche/arrêt).
- **Méthode.** Boucle infinie : lire → décider → agir, en permanence (cycle de scrutation de l'automate, en ms).
- **Résultat.** Le tapis démarre quand un carton est détecté, s'arrête sinon.
- **Interprétation.** L'automate « réfléchit » des centaines de fois par seconde.

| Élément | Rôle | Exemple cellule |
|---|---|---|
| Capteur TOR | état 0/1 | fin de course, vacuostat |
| Capteur analogique | valeur continue | pression en bar, température |
| Actionneur TOR | marche/arrêt | moteur, électrovanne, lampe |
| Actionneur analogique | valeur réglable | vitesse moteur (variateur) |

## Le regard du Système international

- Le temps de cycle de l'automate se mesure en **millisecondes (ms)** : $1\,ms = 10^{-3}\,s$ (unité SI : la seconde, BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Les grandeurs des capteurs portent leurs unités SI : pression en Pa (ou bar, 1 bar = 10⁵ Pa), température en K (ou °C), distance en m.
- Le signal TOR est 0/1 (binaire, chapitre 1) ; souvent 0 V / 24 V en industriel.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Python (ch. 5) :<br/>if, while, fonctions"] --> A["Programme de l'automate<br/>(M221)"]
    A --> O["Boucle ouverte :<br/>agir sans vérifier"]
    A --> F["Boucle fermée :<br/>capteur + correction"]
    F --> T["Chaîne d'information<br/>(techno ch. 3)"]
    A --> R["Objets connectés (ch. 9)"]
    F --> G["Grafcet, régulation<br/>(1re STI2D)"]
```

Les algorithmes des chapitres 3-5 deviennent ici le **programme embarqué** d'un objet réel. La [technologie ch. 3](../technologie-3eme/03-chaine-information.md) détaille la chaîne d'information (acquérir, traiter, communiquer) ; la [technologie ch. 9](../technologie-3eme/09-programmation-robotique.md) applique au robot.

# Exemple travaillé

**Programmer le tapis de la cellule : démarrer quand un carton est détecté, s'arrêter 2 s après son départ.**

```python run
# simulation : capteurs à 1 = carton présent
etat_tapis = 0
passages = [1, 1, 0, 0, 1, 0]   # capteur fin de course au fil du temps
for lecture in passages:
    if lecture == 1:
        etat_tapis = 1           # boucle ouverte : on démarre
        print("carton détecté -> tapis ON")
    else:
        etat_tapis = 0
        print("plus de carton -> tapis OFF")
print("état final du tapis :", "ON" if etat_tapis else "OFF")
```

**Étape 1, structure.** `if capteur == 1: tapis = 1 else: tapis = 0` — condition du chapitre 3 appliquée à un actionneur.

**Étape 2, amélioration (boucle fermée).** Un deuxième capteur, en sortie de tapis, vérifie que le carton est bien parti avant d'arrêter : on ajoute `tant que capteur_sortie == 1: attendre`.

**Étape 3, interpréter.** Boucle ouverte = simple mais aveugle ; boucle fermée = robuste (détecte un bourrage).

![1. Boucle ouverte : capteur → automate → tapis. 2. Boucle fermée : un second capteur en sortie informe l'automate du résultat](img/objets-exemple-tapis.svg)

**Sur le graphe.** Le panneau 2 ajoute la flèche de retour (capteur de sortie → automate) : c'est la boucle fermée.

# Pièges classiques

> **Piège 1** : confondre capteur et actionneur. Le capteur **lit** le monde, l'actionneur **agit** sur le monde **Détection :** un capteur a un câble d'entrée vers l'automate ; un actionneur un câble de sortie.

> **Piège 2** : boucle ouverte sur un processus critique. Démarrer le robot sans vérifier la ventouse → le carton tombe **Détection :** sur un mouvement qui transporte une charge, préférer la boucle fermée (vacuostat).

> **Piège 3** : oublier d'initialiser les sorties. Au démarrage, une sortie non initialisée peut valoir n'importe quoi **Détection :** en début de programme, toutes les sorties à 0.

> **Piège 4** : bloquer l'automate avec « attendre ». Un `while` qui attend un capteur peut bloquer tout le programme si le capteur est défectueux : ajouter un **timeout** (attendre au plus 5 s) **Détection :** toujours une durée max dans une attente.

> **Piège 5** : confondre TOR et analogique. Un capteur TOR donne 0/1 ; lire une pression avec un capteur TOR donne « haut/bas » sans valeur **Détection :** pour une valeur (ex. 6,2 bar), il faut un capteur analogique.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Capteur ou actionneur ? (×1)

Classer : fin de course, lampe, vacuostat, moteur de tapis, bouton arrêt d'urgence, buzzer.

**Solution.** Capteurs : fin de course, vacuostat, bouton arrêt d'urgence. Actionneurs : lampe, moteur de tapis, buzzer.

::: demonstration

**Données.** Liste de composants.

**On cherche.** Le rôle de chacun.

**Raisonnement.** Capteur = mesure une grandeur du monde (entrée). Actionneur = produit un effet (sortie).

**Conclusion.** 3 capteurs, 3 actionneurs ✓.

:::

## Exercice 2 — Boucle ouverte, lampe (×2)

Écrire en pseudo-code : allumer la lampe de signalisation quand un carton est détecté, l'éteindre sinon.

**Solution.**

```
répéter indéfiniment
    si fin_de_course == 1 alors
        lampe ← 1
    sinon
        lampe ← 0
    fin si
fin répéter
```

::: demonstration

**Données.** Capteur TOR, actionneur lampe.

**On cherche.** Le programme.

**Raisonnement.** Boucle infinie + condition (chapitre 3) : lampe = capteur.

**Conclusion.** Boucle ouverte : la lampe reflète le capteur, sans vérification ✓.

:::

```python run
for capteur in (1, 0, 1):
    lampe = 1 if capteur == 1 else 0
    print(f"capteur = {capteur} -> lampe = {lampe}")
```

## Exercice 3 — Boucle fermée, remplissage d'un bac (×3)

Un bac de la cellule se remplit de cartons ; un capteur de niveau haut (TOR) passe à 1 quand le bac est plein. Écrire le programme : démarrer le convoyeur tant que le bac n'est pas plein ; l'arrêter dès que le capteur passe à 1, et allumer un voyant.

**Solution.**

```
répéter indéfiniment
    si niveau_haut == 0 alors
        convoyeur ← 1
        voyant ← 0
    sinon
        convoyeur ← 0
        voyant ← 1
    fin si
fin répéter
```

::: demonstration

**Données.** Capteur niveau_haut (0/1).

**On cherche.** Les états du convoyeur et du voyant.

**Raisonnement.** Le capteur mesure l'état réel du bac (résultat de l'action précédente) : c'est une boucle fermée.

**Conclusion.** Le convoyeur s'arrête automatiquement quand le bac est plein ✓.

:::

```python run
for niveau in (0, 0, 1):
    convoyeur = 1 if niveau == 0 else 0
    voyant = 1 - convoyeur
    print(f"niveau_haut = {niveau} -> convoyeur = {convoyeur}, voyant = {voyant}")
```

## Exercice 4 — Compteur de cartons avec capteur (×4, exercice pivot : cellule de palettisation)

Programmer le comptage des cartons d'une palette (12 par couche, 5 couches = 60) : à chaque détection (front montant du capteur), incrémenter ; afficher le total et arrêter la palette à 60. Simuler avec une liste de lectures capteur.

**Solution.**

```python run
lectures = [1, 0, 1, 0, 1, 0, 1]   # fronts montants simulés (1 = carton)
compteur = 0
ancien = 0
for l in lectures:
    if l == 1 and ancien == 0:      # front montant
        compteur += 1
    ancien = l
print("cartons détectés :", compteur)
print("palette complète (60) ?", compteur >= 60)
```

::: demonstration

**Données.** Lectures TOR successives, seuil 60.

**On cherche.** Le nombre de cartons (fronts montants).

**Raisonnement.** Un carton = un passage de 0 à 1 (front montant) ; on incrémente alors seulement, sinon un carton resterait détecté compterait plusieurs fois.

**Conclusion.** Compteur = nombre de fronts montants ; arrêt à 60 ✓.

:::

![Le signal du capteur (0/1) au fil du temps ; chaque front montant (0→1) incrémente le compteur : 3 cartons détectés](img/objets-ex4-compteur.svg)

**Sur le graphe.** Les 3 fronts montants du signal sont marqués : compteur = 3.

## Exercice 5 — Boucle fermée en lettres, timeout (×5, synthèse)

On veut activer une ventouse et attendre que le vacuostat confirme (niveau = 1), mais au plus $T = 5\,s$ (timeout), sinon déclencher une alarme.

1. Écrire l'algorithme en pseudo-code (avec un compteur de temps).
2. Expliquer pourquoi la boucle « tant que vacuostat == 0 » seule est dangereuse.
3. Simuler en Python : vacuostat qui passe à 1 après 2 s, puis cas où il ne passe jamais (timeout).

**Solution.**

1. 
```
t ← 0
tant que vacuostat == 0 et t < 5 faire
    attendre 0,1 s
    t ← t + 0,1
fin tant que
si vacuostat == 1 alors
    ventouse ← 1
sinon
    alarme ← 1
fin si
```
2. Si le vacuostat est défectueux (toujours 0), la boucle ne s'arrête jamais : l'automate est bloqué (piège 4). Le test `t < 5` garantit la sortie.
3. Simulation :

```python run
def essai(vacuostat_apres):
    t, dt = 0.0, 0.1
    while t < 5:
        if t >= vacuostat_apres:
            return f"OK à t = {t:.1f} s : ventouse activée"
        t += dt
    return "TIMEOUT à t = 5,0 s : alarme"

print(essai(2.0))    # vacuostat OK après 2 s
print(essai(99.0))   # jamais -> timeout
```

::: demonstration

**Théorème (timeout).** La boucle « tant que cond et t < T » termine toujours en au plus T secondes.

**Démonstration.** À chaque tour, t augmente de dt > 0 ; dès que t ≥ T, la condition `t < T` est fausse : la boucle s'arrête. Nombre de tours maximal : T/dt. **Analyse d'unités** : t et T en secondes (s, SI) ✓.

:::

## Exercice 6 — Programme embarqué complet, cycle de la couche (×4)

Écrire en pseudo-code le programme d'une couche de la palette (12 cartons) : pour chaque carton détecté, activer la ventouse, attendre le vacuostat, déplacer, relâcher, incrémenter le compteur ; à 12, allumer le voyant « couche pleine ».

**Solution.**

```
DEBUT
    compteur ← 0
    tant que compteur < 12 faire
        attendre capteur_fin_de_course == 1
        ventouse ← 1
        attendre vacuostat == 1 (timeout 5 s, sinon alarme)
        deplacer_vers_palette()
        ventouse ← 0
        compteur ← compteur + 1
    fin tant que
    voyant_couche ← 1
FIN
```

::: demonstration

**Données.** Seuil 12 cartons, capteurs TOR.

**On cherche.** La structure du programme.

**Raisonnement.** Boucle « tant que » bornée par le compteur (chapitre 4) + boucle fermée sur le vacuostat avec timeout (exercice 5) + incrémentation du compteur.

**Conclusion.** Le programme termine toujours (compteur atteint 12 ; timeout sur le vacuostat) ✓.

:::

```python run
compteur = 0
alarme = 0
while compteur < 12:
    # capteur OK, vacuostat OK (simulé)
    compteur += 1
print("couche terminée :", compteur, "cartons ; alarme =", alarme)
```

## Exercice 7 — Temps de cycle en lettres (×5, synthèse)

Chaque carton prend $t_c = 2{,}5\,s$ (détection + ventouse + déplacement). Une couche de 12 cartons, puis la palette descend et une nouvelle couche commence après $t_p = 10\,s$ (changement de couche).

1. Exprimer la durée $T$ d'une palette de 5 couches en fonction de $t_c$ et $t_p$.
2. Calculer $T$ pour $t_c = 2{,}5\,s$ et $t_p = 10\,s$. (Unité SI : la seconde.)
3. Si la journée fait 8 h, combien de palettes au maximum ?

**Solution.**

1. Une couche dure $12\,t_c$ ; 5 couches + 4 changements de couche (entre les 5 couches) : $T = 5 \times 12\,t_c + 4\,t_p = 60\,t_c + 4\,t_p$.
2. $T = 60 \times 2{,}5 + 4 \times 10 = 150 + 40 = 190\,s$.
3. $8\,h = 28\,800\,s$ ; palettes = $\lfloor 28\,800 / 190 \rfloor = 151$ palettes.

::: demonstration

**Théorème.** Durée d'une palette de $n$ couches de $m$ cartons, cycle $t_c$, changement $t_p$ :

$$T = m\,n\,t_c + (n-1)\,t_p$$

**Démonstration.** Chaque carton dure $t_c$ : $m\,n$ cartons au total. Les changements de couche sont au nombre de $n - 1$ (pas après la dernière). **Analyse d'unités** : $t_c$ et $t_p$ en secondes (s, SI), donc $T$ en s ✓.

:::

```python run
tc, tp, m, n = 2.5, 10, 12, 5
T = m * n * tc + (n - 1) * tp
print(f"T = {m}×{n}×{tc} + {n-1}×{tp} = {T} s")
print(f"8 h = {8*3600} s -> palettes max = {8*3600 // T}")
```

# Ce qu'il faut retenir

- Objet programmable : **capteurs → programme → actionneurs** (boucle infinie de l'automate).
- **Boucle ouverte** : agir sans vérifier ; **boucle fermée** : mesurer le résultat et corriger (asservissement).
- Capteur TOR = 0/1 (ex. 0/24 V) ; analogique = valeur continue (pression, température).
- Compter des événements = détecter les **fronts montants** (0 → 1).
- Toujours un **timeout** dans une attente de capteur.
- Image mentale : le capteur = les yeux, l'actionneur = les mains, le programme = le cerveau.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Classer un composant | capteur (entrée) / actionneur (sortie) | Exercice 1 |
| Agir simplement | boucle ouverte : action = capteur | Exercice 2 |
| Agir robustément | boucle fermée : capteur de résultat + correction | Exercice 3 |
| Compter des passages | front montant 0→1 | Exercice 4 |
| Sécuriser une attente | timeout `t < T` | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [YouTube — capteurs, actionneurs, boucle ouverte/fermée, collège](https://www.youtube.com/results?search_query=capteur+actionneur+boucle+ouverte+ferm%C3%A9e+technologie+cours)
- [Chaîne d'information (technologie 3e, ch. 3)](../technologie-3eme/03-chaine-information.md)
- [Programmation et robotique (technologie 3e, ch. 9)](../technologie-3eme/09-programmation-robotique.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
