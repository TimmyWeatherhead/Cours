---
id: Timmy-TEC-3EM-OTEC-001
titre: L'objet technique et le besoin — la bête à cornes
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, objet technique, besoin, bête à cornes, cahier des charges, palettiseur]
ordre: 1
resume: Tout objet technique répond à un besoin. La bête à cornes pose trois questions simples — à qui rend-il service, sur quoi agit-il, dans quel but — et le cahier des charges transforme le besoin en contraintes chiffrées, en unités du SI. Fil rouge : la cellule de palettisation de l'atelier.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [proportionnalité et pourcentages](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md) (maths 3e) · **Sert à** : [la chaîne d'énergie](02-chaine-energie.md) · [la représentation fonctionnelle](04-representation-fonctionnelle.md) · [le projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · décrire les liens entre usages, besoins et objets techniques ; cahier des charges, exigences et contraintes

# Ce que la notion représente

## Un besoin précède toujours un objet

Dans l'atelier de la biscuiterie, les cartons de biscuits pèsent chacun $12\,kg$ et sortent du convoyeur un par un. **Le besoin** de l'entreprise est simple à énoncer : *empiler ces cartons sur une palette, douze par couche, sans qu'aucune personne ne porte quoi que ce soit*. C'est le besoin qui justifie l'existence de la machine : sans lui, pas de projet.

L'**objet technique** est la réponse matérielle à ce besoin : ici, la **cellule de palettisation** — un convoyeur qui amène les cartons, un robot muni de ventouses qui les saisit, et un automate Schneider M221 qui décide de chaque mouvement.

::: facile
Un **besoin**, c'est une phrase : « il faudrait que… ».
Un **objet technique**, c'est la machine qui répond au besoin.
On ne conçoit jamais un objet sans besoin derrière.
Le besoin se transforme en **contraintes chiffrées**.
:::

## La bête à cornes : trois questions pour poser le besoin

Pour énoncer proprement le besoin d'un objet, on utilise la **bête à cornes** : trois questions, et l'objet au milieu.

1. **À qui rend-il service ?** (l'utilisateur)
2. **Sur quoi agit-il ?** (la matière d'œuvre : ce que l'objet transforme)
3. **Dans quel but ?** (la fonction principale, le « pourquoi »)

![La bête à cornes du palettiseur : l'opérateur logistique à gauche, le palettiseur au centre, les cartons de 12 kg et la palette à droite, le but en bas — « rend service à », « agit sur », « dans quel but ? »](img/01-bete-a-cornes.svg)

Appliquée au palettiseur : il rend service à **l'opérateur logistique** ; il agit sur **les cartons de 12 kg et la palette** ; son but est d'**empiler automatiquement douze cartons par couche**.

::: facile
La bête à cornes pose trois questions : à qui rend-il service ?
Sur quoi agit-il ? Quel est son but ?
Les réponses posent le besoin, avant tout chiffre.
:::

## Du besoin aux contraintes chiffrées : le cahier des charges

Un besoin en français ne suffit pas à fabriquer : il faut le traduire en **cahier des charges fonctionnel (CdCF)**, une liste de contraintes vérifiables, chacune avec une valeur et une unité. Pour la cellule de palettisation :

![Les quatre contraintes du CdCF : cadence 6 cartons/min, masse maxi 12 kg par carton, encombrement 2,0 m × 1,5 m, coût maxi 15 000 EUR](img/01-cdcf-criteres.svg)

::: facile
La bête à cornes répond à trois questions.
Le CdCF liste des contraintes **chiffrées**.
Chaque contrainte a une **unité**.
Une contrainte chiffrée se **vérifie** : calcul, essai ou [contrôle statistique sur une série de mesures](../mathematiques-3eme/08-statistiques.md).
:::

# Les formules

## Cadence et débit

La **cadence** $c$ est le nombre d'objets produits par unité de temps :

$$c = \frac{N}{t}$$

avec $N$ le nombre de cartons et $t$ la durée. Si $t$ est en secondes, $c$ s'exprime en cartons par seconde (carton/s) ; si $t$ est en minutes, en cartons par minute (cartons/min).

La **masse totale** déplacée est le produit de la masse unitaire par le nombre de cartons :

$$M = m \times N$$

Le **débit massique** $q_m$ est la masse transportée par seconde :

$$q_m = m \times c = \frac{M}{t}$$

## Le regard du Système international

- Les sept unités de base du SI sont le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd) — BIPM : https://www.bipm.org/fr/measurement-units/si-base-units
- Ici, la masse $m$ s'exprime en **kg** (unité de base), le temps $t$ en **s** (unité de base). La minute (min) n'est pas une unité SI : on la convertit **avant** tout calcul, $1\,min = 60\,s$. L'heure vaut $3600\,s$. L'euro (EUR) n'est pas une unité SI, mais une unité usuelle du CdCF.
- Tableau d'homogénéité :

| Formule | Vérification d'unités | Résultat |
|---|---|---|
| $c = N / t$ | (sans unité) / s | carton/s |
| $M = m \times N$ | kg × (sans unité) | kg |
| $q_m = m \times c$ | kg × carton/s | kg/s |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Besoin exprimé<br/>(bête à cornes)"] --> C["Contraintes chiffrées<br/>(CdCF, unités SI)"]
    C --> E["Chaîne d'énergie<br/>qui déplace les cartons"]
    C --> F["Représentation fonctionnelle<br/>pieuvre, FAST, SADT"]
    C --> P["Projet technique:<br/>conception et maquettage"]
```

Le fil 2 (grandeurs & mesures) commence ici : poser un besoin, c'est déjà choisir des grandeurs mesurables (masse en kg, cadence en cartons/min, coût en EUR) et leurs unités. Les chapitres suivants réutilisent ces grandeurs : la chaîne d'énergie déplace la masse $M$, le projet technique reprend les contraintes du CdCF.

# Exemple travaillé

**Quelle cadence la cellule doit-elle tenir ?** Une palette complète comporte $5$ couches de $12$ cartons de $12\,kg$, et elle doit être terminée en $10$ minutes. Calculer le nombre de cartons, la cadence en cartons/s et en cartons/min, la masse totale déplacée et le débit massique en kg/h.

**Étape 1, compter les cartons.** On multiplie le nombre de cartons par couche par le nombre de couches :

$$N = 12 \times 5 = 60 \text{ cartons}$$

**Étape 2, convertir la durée en secondes.** La minute n'est pas une unité SI, on convertit avant tout calcul :

$$t = 10\,min = 10 \times 60 = 600\,s$$

**Étape 3, calculer la cadence.** On divise le nombre de cartons par la durée en secondes :

$$c = \frac{N}{t} = \frac{60}{600} = 0{,}1\,carton/s = 0{,}1 \times 60 = 6\,cartons/min$$

**Étape 4, masse totale et débit massique.** Masse totale, par produit :

$$M = m \times N = 12 \times 60 = 720\,kg$$

Débit massique, deux chemins : par la cadence, puis directement par masse et durée :

$$q_m = m \times c = 12 \times 0{,}1 = 1{,}2\,kg/s$$

$$q_m = \frac{M}{t} = \frac{720}{600} = 1{,}2\,kg/s \;✓$$

Les deux chemins donnent la même valeur : c'est le contrôle. En kg/h (une heure vaut $3600\,s$) :

$$q_m = 1{,}2 \times 3600 = 4320\,kg/h$$

Vérification par l'autre chemin : $720\,kg$ par $10\,min$, donc $72 \times 60 = 4320\,kg/h$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m, n_couche, n_couches, t_min = 12, 12, 5, 10
N = n_couche * n_couches
t_s = t_min * 60
c_s = N / t_s
M = m * N
print("cartons N =", N, "; duree t =", t_s, "s")
print("cadence c =", fr(c_s, 1), "carton/s =", fr(N / t_min, 0), "cartons/min")
print("masse totale M =", fr(M, 0), "kg")
q_m = M / t_s
print("débit massique q_m = M/t =", fr(q_m, 1), "kg/s =", fr(q_m * 3600, 0), "kg/h")
```

![Cinq barres de 144 kg (une par couche) et la masse totale de 720 kg : le calcul de l'exemple travaillé](img/01-cadence-palette.svg)

**Sur le graphe.**

- **Barres.** Chaque couche rassemble $12 \times 12 = 144\,kg$ ; les cinq barres ont la même hauteur.
- **Total.** $5 \times 144 = 720\,kg$ : c'est la masse que la cellule doit soulever palette entière.
- **Interprétation.** La cadence de $6$ cartons/min est exactement la contrainte du CdCF : le besoin « une palette en 10 minutes » se lit comme une cadence.

**Étape 5, interpréter.** À $6$ cartons/min, la cellule traite $4320\,kg/h$ de biscuits : c'est le débit massique qui dimensionnera le convoyeur au chapitre suivant.

# Pièges classiques

> **Piège 1 — Confondre besoin et solution.** « On a besoin d'un robot » n'est pas un besoin : c'est déjà une solution. Le besoin, c'est « empiler les cartons sans effort humain ». **Détection** : reformuler la phrase en commençant par « il faudrait que… ».

> **Piège 2 — Oublier de convertir la minute en secondes.** Avec $c = N/t$, mélanger $t = 10$ (min) et un résultat annoncé en carton/s donne $c = 6$ au lieu de $0{,}1$ : facteur 60. **Détection** : écrire l'unité de chaque grandeur avant de diviser.

> **Piège 3 — Compter les couches au lieu des cartons.** $5$ couches, ce n'est pas $5$ cartons mais $5 \times 12 = 60$ cartons. **Détection** : se demander « combien d'objets au total ? ».

> **Piège 4 — Annoncer une cadence sans unité de temps.** « La cadence est 6 » ne veut rien dire : 6 cartons/min ou 6 cartons/s ? **Détection** : accolez toujours l'unité de temps, cartons/min ou cartons/s.

> **Piège 5 — Arrondir en route.** Si l'on écrit $c \approx 0{,}1$ puis qu'on recalcule $M = m \times c \times t$ avec $0{,}1$ arrondi, on obtient $720{,}0$ au lieu de la valeur exacte. **Détection** : ne garder que des valeurs exactes en interne, n'arrondir qu'à la dernière ligne.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Cadence d'un convoyeur

Un convoyeur amène $45$ cartons en $15$ minutes. Calculer la cadence en cartons/min, puis en cartons/s (unité SI).

**Solution.** Cadence en cartons/min :

$$c = \frac{45}{15} = 3\,cartons/min$$

Conversion en cartons/s : on divise par $60$ (car $1\,min = 60\,s$) :

$$c = \frac{3}{60} = 0{,}05\,carton/s$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
N, t_min = 45, 15
print("cadence =", fr(N / t_min, 0), "cartons/min =", fr(N / (t_min * 60), 2), "carton/s")
```

::: demonstration
**Données.** $N$ cartons produits pendant $t$ minutes.
**On cherche.** La cadence en cartons/s.
**Raisonnement.** La cadence est $c = N/t$ ; comme $1\,min = 60\,s$, une durée $t_{min}$ en minutes vaut $t_s = 60 \times t_{min}$ en secondes.
**Étape 1.** On convertit la durée : $t_s = 60 \, t_{min}$.
**Étape 2.** On applique la définition dans le SI : $c = \dfrac{N}{t_s} = \dfrac{N}{60 \, t_{min}}$.
**Conclusion.** $c = \dfrac{N}{60 \, t_{min}}$ carton/s. Analyse d'unités : (sans unité) / s = s⁻¹, cadence en cartons par seconde.
:::

## Exercice 2 (×2) — Palette de 4 couches

Une palette comporte $4$ couches de $10$ cartons de $8\,kg$, assemblée en $8$ minutes. Calculer le nombre total de cartons, la masse totale et la cadence en cartons/min puis en carton/s.

**Solution.** Nombre de cartons : $N = 4 \times 10 = 40$. Masse totale : $M = 8 \times 40 = 320\,kg$. Cadence :

$$c = \frac{40}{8} = 5\,cartons/min = \frac{40}{8 \times 60} = \frac{40}{480} = 0{,}0833\,carton/s$$

(valeur approchée ; la valeur exacte est $c = \frac{1}{12}\,carton/s$).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n, m, t_min = 10, 8, 8
N, couches = n * 4, 4
print("cartons N =", N, "; masse M =", fr(N * m, 0), "kg")
print("cadence =", fr(N / t_min, 0), "cartons/min =", fr(N / (t_min * 60), 4), "carton/s")
```

::: demonstration
**Données.** $n$ cartons par couche, $k$ couches, masse unitaire $m$, durée $t_{min}$.
**On cherche.** $N$, $M$ et $c$ en unité SI.
**Raisonnement.** $N = k \times n$ (somme de $k$ termes égaux à $n$) ; $M = m \times N$ ; $c = N / (60 \, t_{min})$.
**Conclusion.** $N = k n$, $M = m k n$, $c = \dfrac{k n}{60 \, t_{min}}$ carton/s. Analyse d'unités : kg × (sans unité) = kg ; (sans unité)/s = carton/s.
:::

## Exercice 3 (×3) — Bête à cornes d'un portail coulissant

Dresser la bête à cornes d'un portail coulissant de jardin, puis proposer trois contraintes chiffrées pour son CdCF (avec unités).

**Solution.** Bête à cornes : le portail rend service au **propriétaire de la maison** ; il agit sur **le passage (portail + vantail)** ; son but est de **ouvrir et fermer l'entrée sur commande, sans effort**. Trois contraintes chiffrées possibles : temps d'ouverture $\leq 20\,s$ ; largeur de passage $\geq 3{,}0\,m$ ; alimentation $230\,V$ (tension du secteur). Toute autre contrainte chiffrée et justifiée est acceptée.

::: demonstration
**Données.** Un objet technique quelconque et son utilisateur.
**On cherche.** Les trois sommets de la bête à cornes et des contraintes vérifiables.
**Raisonnement.** La fonction principale se formule par un verbe à l'infinitif ; une contrainte chiffrée associe toujours une grandeur, une valeur et une unité SI ou usuelle.
**Conclusion.** Tout besoin se traduit en contraintes de la forme « grandeur $G$ telle que $G \leq G_{max}$ (unité) ». Analyse d'unités : chaque contrainte doit être homogène à sa grandeur.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("portail : ouverture <= 20 s ; passage >=", fr(3.0, 1), "m ; alimentation 230 V")
```

## Exercice 4 (×3) — Vérifier les contraintes du CdCF

On mesure sur la cellule : cadence réelle $5{,}5$ cartons/min (exigé : au moins $6$ cartons/min), masse des cartons $12\,kg$ (exigé : au plus $12\,kg$), encombrement $2{,}0\,m \times 1{,}5\,m$ (exigé : au plus $2{,}0\,m \times 2{,}0\,m$). Pour chaque contrainte, dire si elle est satisfaite et calculer la **marge** (différence entre la valeur exigée et la valeur mesurée).

**Solution.** Cadence : $5{,}5 < 6$, contrainte **non satisfaite**, marge $6 - 5{,}5 = 0{,}5\,cartons/min$ (il manque $0{,}5$ carton/min). Masse : $12 \leq 12$, satisfaite, marge $12 - 12 = 0\,kg$. Encombrement : $2{,}0 \leq 2{,}0$ et $1{,}5 \leq 2{,}0$, satisfaite, marges $0\,m$ et $0{,}5\,m$. **Décision** : la cellule ne tient pas la cadence du CdCF.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("marge cadence =", fr(6 - 5.5, 1), "cartons/min (non satisfait)")
print("marge masse =", fr(12 - 12, 0), "kg ; marges encombrement =", fr(2.0 - 2.0, 0), "m et", fr(2.0 - 1.5, 1), "m")
```

::: demonstration
**Données.** Une contrainte « $G \geq G_{min}$ » ou « $G \leq G_{max}$ » et une valeur mesurée $g$.
**On cherche.** Si la contrainte est satisfaite, et la marge.
**Raisonnement.** Marge = valeur exigée − valeur mesurée, dans le même sens que l'inégalité ; la contrainte est satisfaite si la marge est $\geq 0$.
**Conclusion.** marge $= G_{exigée} - g \geq 0 \iff$ contrainte satisfaite. Analyse d'unités : la marge a l'unité de la grandeur $G$.
:::

## Exercice 5 (×3) — Une grosse palette

Une palette compte $6$ couches de $12$ cartons de $15\,kg$, assemblée en $12$ minutes. Calculer le nombre de cartons, la masse totale, la cadence en cartons/min et en carton/s, et le débit massique en kg/s puis en kg/h (deux chemins).

**Solution.** $N = 6 \times 12 = 72$ cartons ; $M = 15 \times 72 = 1080\,kg$ ;

$$c = \frac{72}{12} = 6\,cartons/min = \frac{72}{720} = 0{,}1\,carton/s$$

$$q_m = m \times c = 15 \times 0{,}1 = 1{,}5\,kg/s \qquad q_m = \frac{M}{t} = \frac{1080}{720} = 1{,}5\,kg/s \;✓$$

En kg/h : chemin 1, $1{,}5 \times 3600 = 5400\,kg/h$ ; chemin 2, $\frac{1080}{12} \times 60 = 5400\,kg/h$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
N, m, t_min = 6 * 12, 15, 12
M = N * m
c_s = N / (t_min * 60)
q_s = m * c_s
print("N =", N, "; M =", fr(M, 0), "kg ; c =", fr(N / t_min, 0), "cartons/min =", fr(c_s, 1), "carton/s")
print("q =", fr(q_s, 1), "kg/s =", fr(q_s * 3600, 0), "kg/h ; chemin 2 :", fr(M / t_min * 60, 0), "kg/h")
```

::: demonstration
**Données.** $k$ couches de $n$ cartons de masse $m$, durée $t_{min}$.
**On cherche.** $N$, $M$, $c$, $q_m$.
**Raisonnement.** $N = k n$ ; $M = m N$ ; $c = N / (60 \, t_{min})$ ; $q_m = m c = M / t_s$.
**Conclusion.** $N = k n$, $M = m k n$, $c = \dfrac{k n}{60 t_{min}}$, $q_m = \dfrac{m k n}{60 t_{min}}$ kg/s. Analyse d'unités : kg/s homogène.
:::

## Exercice 6 (×4) — Pivot SI : débit massique de la cellule (exercice pivot)

La cellule de palettisation fonctionne à la cadence de $6$ cartons/min, chaque carton pesant $12\,kg$. Calculer le débit massique en kg/s (unité SI), puis en kg/h. Vérifier par un second chemin en passant par la masse d'une palette de $60$ cartons assemblée en $10$ min.

**Solution.** Chemin 1, par la cadence : $c = 6/60 = 0{,}1\,carton/s$, donc

$$q_m = m \times c = 12 \times 0{,}1 = 1{,}2\,kg/s \qquad q_m = 1{,}2 \times 3600 = 4320\,kg/h$$

Chemin 2, par la palette : $M = 720\,kg$ en $t = 600\,s$, donc $q_m = 720/600 = 1{,}2\,kg/s$, et en kg/h : $q_m = \frac{720}{10} \times 60 = 4320\,kg/h$ ✓. Les deux chemins coïncident.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m, c_min = 12, 6
q_s = m * c_min / 60
q_h = q_s * 3600
print("debit massique =", fr(q_s, 1), "kg/s =", fr(q_h, 0), "kg/h")
print("chemin 2 :", fr(12 * 60 / 10 * 60, 0), "kg/h")
```

::: demonstration
**Données.** Masse unitaire $m$ (kg), cadence $c$ (carton/s), ou bien masse totale $M$ et durée $t$ (s).
**On cherche.** Le débit massique $q_m$.
**Raisonnement.** Par définition $q_m = M/t$ ; or $M = m \times N$ et $c = N/t$, donc $q_m = m \times N / t = m \times c$. Les deux chemins sont le même calcul réécrit.
**Conclusion.** $q_m = m \, c = \dfrac{M}{t}$ (kg/s). Analyse d'unités : kg × s⁻¹ = kg/s ; kg / s = kg/s. Conversion : $1\,kg/h = \dfrac{1}{3600}\,kg/s$.
:::

## Exercice 7 (×5) — Généralisation littérale

Une machine emballe $n$ cartons de masse $m$ (en kg) en $t_{min}$ minutes.

1. Donner la cadence $c$ en cartons/s, littéralement.
2. Donner le débit massique $q_m$ en kg/s, littéralement.
3. Application : retrouver les valeurs de l'exemple travaillé ($n$ cartons au total, $t_{min} = 10$). Ouvrir vers le chapitre suivant : de quoi dépendra l'énergie nécessaire pour déplacer la masse $M$ ?

**Solution.**

1. $c = \dfrac{n}{60 \, t_{min}}$ carton/s (conversion min → s faite avant).
2. $q_m = m \times c = \dfrac{m \, n}{60 \, t_{min}}$ kg/s.
3. Avec $n = 60$ et $t_{min} = 10$ : $c = 60/600 = 0{,}1\,carton/s$ et $q_m = 12 \times 0{,}1 = 1{,}2\,kg/s$ : on retrouve l'exemple travaillé. **Ouverture** : déplacer une masse demande de l'énergie — c'est la chaîne d'énergie du chapitre suivant.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def cadence(n, t_min):
    return n / (t_min * 60)
print("c(n, t) = n / (60 t) ; pour n = 60, t = 10 min :", fr(cadence(60, 10), 1), "carton/s")
```

::: demonstration
**Données.** $n$ cartons de masse $m$ en $t_{min}$ minutes.
**On cherche.** $c$ et $q_m$ en lettres.
**Raisonnement.** Conversion $t_s = 60 \, t_{min}$ ; définition $c = n / t_s$ ; définition $q_m = m \, c$.
**Conclusion.** $c = \dfrac{n}{60 \, t_{min}}$ carton/s et $q_m = \dfrac{m n}{60 \, t_{min}}$ kg/s. Analyse d'unités : kg/s homogène à kg × s⁻¹.
:::

# Ce qu'il faut retenir

- Un **objet technique** répond à un **besoin** ; la **bête à cornes** pose les trois questions (à qui, sur quoi, quel but).
- Le **CdCF** traduit le besoin en **contraintes chiffrées**, chacune avec une unité.
- Cadence $c = N/t$ ; masse totale $M = m \times N$ ; débit massique $q_m = m \times c = M/t$.
- Toujours convertir dans le SI **avant** le calcul : $1\,min = 60\,s$, $1\,h = 3600\,s$.
- Deux chemins de calcul doivent donner le même résultat : c'est le contrôle.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Poser le besoin d'un objet | bête à cornes (3 questions) | Ce que la notion représente |
| Traduire le besoin en contraintes | CdCF : grandeur + valeur + unité | Exemple travaillé |
| Calculer une cadence | $c = N/t$ (convertir min → s) | Exercice 1 |
| Calculer une masse totale | $M = m \times N$ | Exemple travaillé → étape 4 |
| Calculer un débit massique | $q_m = m \, c = M/t$ | Exercice 6 (pivot SI) |
| Vérifier un résultat | second chemin de calcul | Exemple travaillé |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités de base du SI (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours de technologie — bête à cornes et CdCF (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+b%C3%AAte+%C3%A0+cornes+cahier+des+charges)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
