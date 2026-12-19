---
id: Timmy-TEC-3EM-RFON-001
titre: Représenter la fonction d'un objet — pieuvre, FAST, SADT
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, représentation fonctionnelle, diagramme pieuvre, FAST, SADT, CdCF]
ordre: 4
resume: Trois outils graphiques décrivent un objet avant de le fabriquer : le diagramme pieuvre (fonction principale et contraintes), le FAST (comment la réaliser) et l'actigramme SADT (entrées, sorties, contrôles, mécanismes). Chaque contrainte du CdCF se chiffre en unités SI (EUR, m, kg, cartons/min). Fil rouge : la cellule de palettisation.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md) · **Sert à** : [le projet technique : CdCF → maquettage](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · modes de représentation d'un objet technique : croquis, schéma, graphique, algorithme, modélisation

> **Au-delà du programme** · La pieuvre, le FAST et le SADT ne sont pas nommés par le programme de 2024. Ce sont trois modes de représentation possibles, utiles pour un projet.

# Ce que la notion représente

## Le diagramme pieuvre (diagramme des interactions)

Le **diagramme pieuvre** relie la **fonction principale (FP)** de l'objet à son environnement : à qui il rend service, sur quoi il agit, dans quel but — et les **fonctions de contrainte (FC)** imposées par le cahier des charges.

![Le diagramme pieuvre de la cellule : FP « palettiser les cartons » au centre ; à qui ? l'opérateur logistique ; sur quoi ? cartons et palette ; but ? empiler 12 cartons par couche ; et les contraintes FC1 à FC6 (sécurité, alimentation, cadence, masse, encombrement 2,0 m × 1,5 m, coût 15 000 EUR)](img/04-pieuvre.svg)

::: facile
Au centre : la **fonction principale** (FP).
Autour : l'utilisateur, la matière, le but.
Sur le côté : les **contraintes (FC)** du CdCF.
Une FC se chiffre : valeur + unité.
:::

## Le FAST : comment réaliser la fonction ?

L'arbre **FAST** (Function Analysis System Technique) décompose la fonction principale en **fonctions techniques**, reliées par la question « comment ? ».

![L'arbre FAST du palettiseur : la fonction « palettiser les cartons » se réalise par amener, saisir, déplacer, déposer, évacuer](img/04-fast.svg)

::: facile
FAST (Function Analysis System Technique) = arbre « comment ? » de la fonction.
Chaque branche répond à la question « comment ? ».
De gauche à droite : du général au particulier.
:::

## L'actigramme SADT

L'**actigramme SADT** de niveau A-0 décrit l'activité globale comme une boîte avec quatre flèches : **entrées** (ce qui entre), **sorties** (ce qui sort), **contrôles** (ce qui pilote, en haut), **mécanismes** (ce qui réalise, en bas).

![Actigramme SADT A-0 : entrées (cartons, palette, énergie 230 V~) à gauche, contrôle (CdCF, sécurité) en haut, sortie (palette pleine) à droite, mécanisme (la cellule) en bas](img/04-sadt.svg)

::: facile
SADT (System Analysis and Design Technique), actigramme A-0 : une boîte, quatre flèches.
Entrées à gauche, sorties à droite.
Contrôle en haut, mécanisme en bas.
:::

# Les formules

## Contraintes et marges

Une contrainte s'écrit avec une inégalité et se vérifie par une **marge** :

$$\text{marge} = G_{exigée} - g_{mesurée} \geq 0 \iff \text{contrainte satisfaite}$$

Le **coût total** est la somme des postes ; il se compare au budget :

$$C = \sum_i c_i \qquad \text{marge}_{coût} = B - C$$

L'**encombrement au sol** est une surface :

$$S = L \times l$$

## Le regard du Système international

- Le mètre (m) est l'unité de base ; le mètre carré (m²) en est dérivée : $1\,m^2 = 1\,m \times 1\,m$, et $1\,m^2 = 10^4\,cm^2$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- L'euro (EUR) n'est pas une unité SI mais l'unité usuelle des coûts de CdCF ; on peut aussi écrire $15\,kEUR = 15\,000\,EUR$.
- Conversions avant calcul : $2{,}0\,m = 200\,cm$, donc $S = 200 \times 150 = 30\,000\,cm^2 = 3{,}0\,m^2$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $S = L l$ | m × m | m² ✓ |
| $C = \sum c_i$ | EUR + EUR + … | EUR ✓ |
| $\text{marge} = G_{exigée} - g$ | même unité des deux côtés | unité de $G$ ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin (ch. 1)"] --> B["Pieuvre : FP + FC"]
    B --> C["FAST : fonctions techniques"]
    B --> D["SADT A-0 : entrées/sorties"]
    C --> E["Projet : CdCF validé,<br/>maquette, essais (ch. 10)"]
```

Ces trois outils servent à passer du besoin (chapitre 1) au projet (chapitre 10) : la pieuvre pose les contraintes, le FAST organise la solution, le SADT la décrit globalement.

# Exemple travaillé

**Chiffrer les contraintes de coût et d'encombrement de la cellule.** Le devis se répartit en quatre postes : robot 2 axes $8\,000\,EUR$, convoyeur $3\,500\,EUR$, automate et capteurs $2\,500\,EUR$, structure $1\,000\,EUR$. Le budget est $B = 15\,000\,EUR$. L'encombrement est $L = 2{,}0\,m \times l = 1{,}5\,m$. Calculer le coût total, la marge, la part du robot en pourcentage, et la surface au sol en m² puis en cm².

**Étape 1, sommer les postes.**

$$C = 8\,000 + 3\,500 + 2\,500 + 1\,000 = 15\,000\,EUR$$

**Étape 2, marge sur le coût.** $\text{marge} = B - C = 15\,000 - 15\,000 = 0\,EUR$ : le devis tient exactement le budget, contrainte FC6 satisfaite (marge $\geq 0$).

**Étape 3, part du robot.**

$$\frac{8\,000}{15\,000} \times 100 = 53{,}33\,\% \text{ (valeur approchée)}$$

Une part d'un total, en pourcentage : [chapitre maths 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md).

**Étape 4, surface au sol, deux chemins.** En m² : $S = 2{,}0 \times 1{,}5 = 3{,}0\,m^2$. En cm² (chemin 2, conversions d'abord) : $2{,}0\,m = 200\,cm$ et $1{,}5\,m = 150\,cm$, donc $S = 200 \times 150 = 30\,000\,cm^2$. Contrôle : $30\,000\,cm^2 = 30\,000 \times 10^{-4} = 3{,}0\,m^2$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
postes = [8000, 3500, 2500, 1000]
total = sum(postes)
budget = 15000
print("total =", format(total, ",d").replace(",", " "), "EUR ; budget =", budget, "EUR ; marge =", budget - total, "EUR")
print("part du robot =", fr(postes[0] / total * 100, 2), "%")
```

![Les quatre postes du devis en barres : 8 000, 3 500, 2 500, 1 000 EUR ; total 15 000 EUR, marge 0 EUR, le robot pèse 53,33 % du coût](img/04-cout-cdcf.svg)

**Sur le graphe.**

- **Barres.** Chaque poste a sa hauteur proportionnelle à son coût en EUR.
- **Total.** $C = 15\,000\,EUR$, égal au budget : marge nulle, le moindre dépassement casserait FC6.
- **Interprétation.** Le robot concentre plus de la moitié du coût : c'est le poste à surveiller dans le projet (chapitre 10).

**Étape 5, interpréter.** Une marge nulle est acceptable mais fragile : au chapitre 10, on gardera une marge de sécurité sur le coût.

# Pièges classiques

> **Piège 1 — Mettre une contrainte dans la fonction principale.** « Palettiser vite » n'est pas la FP : la FP est « palettiser les cartons » ; la cadence est une FC. **Détection** : la FP se formule avec un verbe à l'infinitif et un complément, sans chiffre.

> **Piège 2 — Oublier les contraintes dans la pieuvre.** Sans FC, le diagramme décrit un rêve, pas un cahier des charges. **Détection** : toute pieuvre doit avoir un cartouche de contraintes chiffrées.

> **Piège 3 — Inverser entrées et sorties du SADT.** Les cartons entrent (flèche vers la boîte), la palette pleine sort (flèche qui s'en va). **Détection** : suivre le sens de la flèche.

> **Piège 4 — Confondre contrôle et mécanisme.** Le CdCF pilote (contrôle, en haut) ; la cellule réalise (mécanisme, en bas). **Détection** : qui agit, qui décide ?

> **Piège 5 — Calculer une surface sans convertir.** $2 \times 1{,}5 = 3$ n'est pas $3\,cm^2$ si les longueurs étaient en m. **Détection** : convertir d'abord, ou vérifier $m^2 = 10^4\,cm^2$.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Pieuvre d'un aspirateur robot

Dresser les trois sommets de la bête à cornes / pieuvre d'un aspirateur robot de maison, et son but.

**Solution.** À qui ? l'habitant de la maison. Sur quoi ? la poussière et le sol. But ? nettoyer le sol automatiquement, sans intervention. FP : « nettoyer le sol ».

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
sommets = ["utilisateur", "matière", "but"]
print("bête à cornes :", len(sommets), "sommets + l'objet au centre")
```

::: demonstration
**Données.** Un objet et son utilisateur.
**On cherche.** Les trois sommets de la pieuvre.
**Raisonnement.** La pieuvre a toujours trois sommets autour de la FP : utilisateur, matière d'œuvre, but.
**Conclusion.** FP au centre + 3 sommets + FC latérales. Analyse d'unités : la FP n'a pas d'unité, les FC en ont une.
:::

## Exercice 2 (×2) — FAST d'un portail coulissant

Décomposer la fonction « ouvrir le portail » en trois fonctions techniques (FAST), reliées par « comment ? ».

**Solution.** « Ouvrir le portail » se réalise par : (1) détecter la commande (télécommande, digicode) ; (2) alimenter et commander le moteur (variateur) ; (3) entraîner le vantail (crémaillère). Chaque flèche répond à « comment ? ».

::: demonstration
**Données.** Une fonction principale $F_0$.
**On cherche.** Ses fonctions techniques.
**Raisonnement.** Chaque fonction technique $F_i$ répond à la question « comment réaliser $F_{i-1}$ ? ».
**Conclusion.** FAST = arbre de fonctions où chaque niveau répond à « comment ? ». Analyse d'unités : sans unité (fonctions).
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
ft = ["detecter la commande", "alimenter le moteur", "entrainer le vantail"]
print("FAST du portail :", len(ft), "fonctions techniques")
```

## Exercice 3 (×3) — Fonction ou contrainte ?

Parmi : « alimenter le moteur en 230 V », « respecter la norme de sécurité », « déplacer le portail en moins de 20 s », « être de couleur grise » — lesquels sont des fonctions de contrainte FC (avec unité) ?

**Solution.** « Alimenter en 230 V » (FC, unité V), « sécurité » (FC, norme), « moins de 20 s » (FC, unité s) sont des FC. « Couleur grise » est un critère d'esthétique, souvent traité comme FC sans unité SI (critère qualitatif).

::: demonstration
**Données.** Une liste d'exigences.
**On cherche.** Lesquelles sont des contraintes.
**Raisonnement.** Une FC s'impose à la solution sans la définir ; elle se vérifie (valeur + unité ou critère).
**Conclusion.** FC = exigence extérieure à la FP. Analyse d'unités : chaque FC chiffrable a une unité.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
ex = ["alimenter en 230 V", "securite", "moins de 20 s", "couleur grise"]
print("exigences :", len(ex), "dont FC chiffrables : 230 V, 20 s")
```

## Exercice 4 (×3) — Devis d'un convoyeur

Un convoyeur revient à : châssis $1\,200\,EUR$, motoréducteur $2\,800\,EUR$, variateur $900\,EUR$, capteurs $300\,EUR$. Budget : $5\,500\,EUR$. Calculer le coût total, la marge, et le pourcentage du poste le plus cher.

**Solution.** $C = 1\,200 + 2\,800 + 900 + 300 = 5\,200\,EUR$ ; marge $= 5\,500 - 5\,200 = 300\,EUR \geq 0$ ✓. Poste le plus cher : motoréducteur, $2\,800/5\,200 \times 100 \approx 53{,}85\,\%$ (valeur approchée).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
postes = [("châssis", 1200), ("motoréducteur", 2800), ("variateur", 900), ("capteurs", 300)]
B = 5500
total = sum(p for _, p in postes)
print("total =", format(total, ",d").replace(",", " "), "EUR ; marge =", B - total, "EUR ; poste le plus cher :", max(postes, key=lambda t: t[1])[0], "=", fr(max(p for _, p in postes) / total * 100, 2), "%")
```

::: demonstration
**Données.** Postes $c_i$, budget $B$.
**On cherche.** $C$, marge, pourcentage du plus gros poste.
**Raisonnement.** $C = \sum c_i$ ; marge $= B - C$ ; $p_{max} = \dfrac{\max c_i}{C} \times 100$.
**Conclusion.** marge $\geq 0 \iff$ budget tenu. Analyse d'unités : EUR ; % sans unité.
:::

## Exercice 5 (×3) — SADT A-0 du palettiseur

Lister, pour l'actigramme A-0 « palettiser des cartons », deux entrées, une sortie, un contrôle et le mécanisme.

**Solution.** Entrées : cartons à palettiser, palette vide, énergie (230 V~, air 6 bar). Sortie : palette pleine évacuée. Contrôle : CdCF (cadence, masse, coût) et sécurité. Mécanisme : la cellule de palettisation (convoyeur + robot + M221).

::: demonstration
**Données.** Une activité $A$.
**On cherche.** Ses quatre flèches SADT.
**Raisonnement.** Entrées = ce que $A$ transforme ; sorties = le résultat ; contrôle = ce qui pilote ; mécanisme = ce qui réalise.
**Conclusion.** A-0 = boîte + 4 flèches typées. Analyse d'unités : les entrées/sorties sont des flux (cartons, EUR…), le contrôle des grandeurs (s, kg).
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("SADT A-0 : 2 entrees, 1 sortie, 1 controle, 1 mecanisme")
```

## Exercice 6 (×4) — Pivot SI : l'encombrement en unités SI

L'encombrement de la cellule est $2{,}0\,m \times 1{,}5\,m$. Calculer la surface en m² (unité dérivée SI), puis en cm² par deux chemins (conversion m → cm d'abord, ou m² → cm² directement). Rappeler que $1\,m^2 = 10^4\,cm^2$.

**Solution.** $S = 2{,}0 \times 1{,}5 = 3{,}0\,m^2$. Chemin 1 : $S = 3{,}0 \times 10^4 = 30\,000\,cm^2$. Chemin 2 : $200\,cm \times 150\,cm = 30\,000\,cm^2$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
L, l = 2.0, 1.5
surf = L * l
print("surface au sol =", fr(L, 1), "m x", fr(l, 1), "m =", fr(surf, 1), "m2 =", format(int(surf * 1e4), ",d").replace(",", " "), "cm2 ; chemin 2 : 200 cm x 150 cm =", 200 * 150, "cm2")
```

::: demonstration
**Données.** $L$ et $l$ en m.
**On cherche.** $S$ en m² puis en cm².
**Raisonnement.** $S = L l$ ; conversions $1\,m = 100\,cm$, $1\,m^2 = 10^4\,cm^2$.
**Conclusion.** $S = L l$ (m²) $= 10^4 L l$ (cm²). Analyse d'unités : m × m = m² ; m² × 10⁴ = cm² ✓.
:::

## Exercice 7 (×5) — Généralisation littérale : marge d'une contrainte

Une contrainte s'écrit « $G \leq G_{max}$ » (ou $G \geq G_{min}$). Donner littéralement la marge $\text{marge} = G_{max} - g$ et la condition de satisfaction. Appliquer au coût ($B = 15\,000\,EUR$, $C = 14\,200\,EUR$) et à la masse ($G_{max} = 12\,kg$, $m = 12\,kg$). Ouvrir vers le chapitre 10 : ces marges deviennent les critères de validation du projet.

**Solution.** Contrainte satisfaite $\iff \text{marge} = G_{max} - g \geq 0$. Coût : marge $= 15\,000 - 14\,200 = 800\,EUR \geq 0$ ✓. Masse : marge $= 12 - 12 = 0\,kg \geq 0$ ✓ (limite). **Ouverture** : au chapitre 10, chaque critère du CdCF aura sa marge calculée lors des essais de recette.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def marge(G_max, g):
    return G_max - g
print("marge(G_max, g) = G_max - g ; exemple : marge(15000, 14200) =", marge(15000, 14200), "EUR")
```

::: demonstration
**Données.** $G_{max}$, $g$ (même unité).
**On cherche.** La marge et la condition.
**Raisonnement.** Définition de la marge ; inégalité de satisfaction.
**Conclusion.** marge $= G_{max} - g \geq 0$. Analyse d'unités : la marge a l'unité de $G$ (EUR, kg, s…).
:::

# Ce qu'il faut retenir

- **Pieuvre** : FP au centre, 3 sommets (à qui, sur quoi, quel but), FC chiffrées sur le côté.
- **FAST** : chaque fonction technique répond à « comment ? ».
- **SADT A-0** : entrées (gauche), sorties (droite), contrôle (haut), mécanisme (bas).
- **Marge** : $\text{marge} = G_{exigée} - g \geq 0 \iff$ contrainte satisfaite ; coût $C = \sum c_i$ ; surface $S = L l$.
- Conversions : $1\,m^2 = 10^4\,cm^2$ ; $1\,m = 100\,cm$ ; EUR unité usuelle du CdCF.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Poser la fonction et les contraintes | pieuvre (FP + FC) | Ce que la notion représente |
| Décomposer en fonctions techniques | FAST (« comment ? ») | Exemple |
| Décrire l'activité globale | SADT A-0 (4 flèches) | Exemple |
| Vérifier une contrainte | marge $= G_{exigée} - g \geq 0$ | Ex. 7 |
| Chiffrer un coût | $C = \sum c_i$ ; comparer au budget | Exemple travaillé |
| Calculer un encombrement | $S = L l$ (m², puis cm²) | Ex. 6 (pivot SI) |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités dérivées du SI : m² (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours de technologie — pieuvre, FAST, SADT (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+diagramme+pieuvre+FAST+SADT)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
