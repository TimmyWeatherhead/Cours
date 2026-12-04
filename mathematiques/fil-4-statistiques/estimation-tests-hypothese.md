---
titre: Estimation et tests d'hypothèse (F115)
niveau: avance
tags: [but-gmp, F115, estimation, intervalle de confiance, tests, échantillonnage, qualité]
ordre: 5
resume: Passer d'un échantillon à une décision sur la machine — intervalle de confiance sur moyenne, variance et fréquence, tests d'hypothèse — la fiche F115 du PPN.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Fiche PPN : F115 (S1)** · **Vient de** : [loi normale et échantillonnage](loi-normale-echantillonnage.md) · **Sert à** : MSP et capabilité, fiabilité, plans d'échantillonnage (BUT)

# Ce que la notion représente

On ne mesure jamais toute la production : on mesure un **échantillon**, et on doit décider pour **toute la machine**. L'estimation donne un **intervalle** plausible pour le vrai réglage ; le test confronte cet intervalle à une **hypothèse** et tranche.

```mermaid
flowchart LR
    E["Échantillon de n pièces<br/>mesurées"] --> P["Estimations : x̄, s"]
    P --> I["Intervalle de confiance<br/>sur μ : x̄ ± z·s/√n"]
    I --> T{"Test : μ = cible ?<br/>comparer 2 machines ?"}
    T -- "cible dans l'intervalle" --> OK["Décision : process conforme"]
    T -- "cible hors intervalle" --> KO["Décision : régler / recentrer"]
```

> **À retenir** : l'intervalle de confiance, c'est la loi normale appliquée à $\bar{X}$ (dispersion $\sigma/\sqrt{n}$) — on y ajoute une **décision**.

# La formule

**Intervalle de confiance à 95 % sur la moyenne** ($\sigma$ connu, ou $n$ grand) :

$$IC = \left[\bar{x} - z\frac{\sigma}{\sqrt{n}} \ ; \ \bar{x} + z\frac{\sigma}{\sqrt{n}}\right] \qquad z = 1{,}96 \text{ à } 95\ \% \ ; \ z = 2{,}58 \text{ à } 99\ \%$$

**Estimation de la variance** (échantillon) : $s^2 = \dfrac{1}{n-1}\sum(x_i - \bar{x})^2$.

**Test sur une moyenne** (hypothèse nulle $H_0 : \mu = \mu_0$) : on calcule la statistique

$$Z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}} \qquad \begin{cases} |Z| \le 1{,}96 & \Rightarrow \text{on garde } H_0 \\ |Z| > 1{,}96 & \Rightarrow \text{on rejette } H_0 \text{ (au seuil 5 \%)} \end{cases}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $\bar{x}$, $s$ | moyenne et écart-type **de l'échantillon** | estimation de $\mu$, $\sigma$ |
| $z$ | quantile de la loi normale | dépend du niveau de confiance |
| $n - 1$ | au dénominateur de $s^2$ | on "perd" un degré de liberté |
| $H_0$ | l'hypothèse par défaut | "la machine est bien réglée" |
| seuil 5 % | risque de fausse alerte accepté | rejeter à tort une machine correcte |

Le PPN demande d'appliquer ces outils **avec un tableur** : moyenne (`MOYENNE`), écart-type (`ECARTYPE.STANDARD`), demi-largeur de l'intervalle de confiance (`INTERVALLE.CONFIANCE.NORMAL`, ou `INTERVALLE.CONFIANCE.STUDENT` pour un petit échantillon).

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Loi normale et<br/>échantillonnage (Tle)"] --> N["Estimation et<br/>tests (F115)"] --> E1["MSP et capabilité :<br/>décider en continu"]
    N --> E2["Plans d'échantillonnage<br/>de contrôle"]
    E1 --> E3["Fiabilité : durée de vie<br/>estimée sur échantillon"]
```

Au lycée, on **calculait** des probabilités sur une loi normale donnée. Ici, $\mu$ et $\sigma$ du processus sont **inconnus** : on les estime depuis l'échantillon, avec leur incertitude, puis on **décide**. C'est le maillon qui transforme les maths en outil de décision qualité — exactement l'objectif de la fiche F115 : *"utiliser les outils de probabilités/statistiques pour les applications, en particulier en contrôle-qualité"*.

# Exemple travaillé

Sur 36 pièces, diamètre moyen $\bar{x} = 25{,}03$ mm, écart-type $s = 0{,}012$ mm. Cible : 25,00 mm.

1. Écart-type de la moyenne : $\dfrac{s}{\sqrt{n}} = \dfrac{0{,}012}{6} = 0{,}002$ mm.
2. Intervalle de confiance à 95 % :

$$IC = 25{,}03 \pm 1{,}96 \times 0{,}002 = [25{,}026 \ ; \ 25{,}034] \text{ mm}$$

3. La cible 25,00 mm est **hors intervalle** : on rejette l'hypothèse "la machine est centrée". La machine est décentrée d'environ +0,03 mm — il faut la régler.

# Pièges classiques

> **Piège classique** : diviser par $\sqrt{n}$ là où il faut $n$, ou l'inverse. L'intervalle de confiance sur **la moyenne** rétrécit en $\sigma/\sqrt{n}$ ; l'intervalle de tolérance sur **les pièces individuelles** reste $\pm z\sigma$. Confondre les deux rend la décision fausse.

> **Piège n°2** : croire qu'un IC à 95 % signifie "μ a 95 % de chances d'être dedans". Signification exacte : si l'on répétait l'échantillonnage très souvent, 95 % des intervalles calculés contiendraient μ. L'intervalle est aléatoire, pas le paramètre.

> **Piège n°3** : utiliser 1,96 sans vérifier les conditions. L'IC normal suppose $n$ assez grand (règle usuelle $n \ge 30$) ou σ connu. Pour un petit échantillon, c'est la loi de Student (et $t$ à la place de $z$) qu'il faut utiliser.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Intervalle de confiance sur une fréquence

Sur 400 pièces, 28 sont défectueuses. Donner la fréquence observée et son intervalle de confiance à 95 % (approximation $f \pm 1{,}96\sqrt{f(1-f)/n}$).

**Solution**

1. $f = 28/400 = 0{,}07$.
2. $\sqrt{f(1-f)/n} = \sqrt{0{,}07 \times 0{,}93/400} = \sqrt{0{,}000163} \approx 0{,}0128$.
3. $IC = [0{,}07 - 1{,}96 \times 0{,}0128 \ ; \ 0{,}07 + 1{,}96 \times 0{,}0128] = [0{,}045 \ ; \ 0{,}095]$. Le taux de rebut réel de la machine est compris entre 4,5 % et 9,5 % (confiance 95 %).

## Exercice 2 — Comparer deux machines (exercice pivot : réception d'un investissement)

**Énoncé.** Le cahier des charges impose un diamètre cible de 18,000 mm. Deux fournisseurs proposent un centre d'usinage. Chaque machine produit 50 pièces d'essai :

- Machine X : $\bar{x} = 18{,}002$ mm, $s = 0{,}010$ mm
- Machine Y : $\bar{y} = 18{,}012$ mm, $s = 0{,}010$ mm

1. Donner l'IC à 95 % de la moyenne de chaque machine.
2. Lequel des deux est **centré** sur la cible ?
3. Une machine "capable mais décentrée" peut-elle être recadrée ? Et une machine "centrée mais trop dispersée" ?

**Solution**

1. $\sigma_{\bar{X}} = 0{,}010/\sqrt{50} \approx 0{,}0014$ mm. IC(X) $= 18{,}002 \pm 1{,}96 \times 0{,}0014 = [17{,}999 \ ; \ 18{,}005]$ ; IC(Y) $= 18{,}012 \pm 0{,}003 = [18{,}009 \ ; \ 18{,}015]$.
2. La cible 18,000 est dans l'IC de X et **hors** de celui de Y : X est centrée, Y est décentrée de ~+0,012 mm (test : $Z = \frac{0{,}012}{0{,}0014} \approx 8{,}5 \gg 1{,}96$, décentrage très significatif).
3. Un **décentrage se corrige** en déplaçant le zéro programme (réglage) ; une **dispersion excessive** ne se corrige pas par réglage — elle exige une maintenance ou un changement de machine. C'est pour cela qu'on juge d'abord la dispersion (capabilité), puis le centrage : ce sera l'objet du chapitre suivant.

# Ce qu'il faut retenir

- $IC = \bar{x} \pm z\,\sigma/\sqrt{n}$ : la formule décisionnelle du fil rouge 4.
- Estimer une moyenne, une variance ($s^2$ à $n-1$), une fréquence — c'est le programme de la fiche F115.
- Un test d'hypothèse compare la cible à l'intervalle : $|Z| > 1{,}96$ → on rejette $H_0$.
- En GMP : réception de machine, réglage, tableur qualité — et fondation de la MSP.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Encadrer la moyenne vraie | $\bar{x} \pm 1{,}96\,\sigma/\sqrt{n}$ | La formule |
| Estimer la variance | $s^2 = \frac{1}{n-1}\sum(x_i - \bar{x})^2$ | La formule |
| Estimer un taux de rebut | $f \pm 1{,}96\sqrt{f(1-f)/n}$ | Exercice 1 |
| Tester le centrage | $Z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$, seuil ±1,96 | La formule |
| Trancher un choix de machine | comparer IC des moyennes à la cible | Exercice 2 |

# Ressources et liens

- [YouTube — intervalle de confiance et estimation](https://www.youtube.com/results?search_query=intervalle+de+confiance+estimation+cours)
- [YouTube — test d'hypothèse sur une moyenne](https://www.youtube.com/results?search_query=test+d%27hypoth%C3%A8se+moyenne+loi+normale)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
