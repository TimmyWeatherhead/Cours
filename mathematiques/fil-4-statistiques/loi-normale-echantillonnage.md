---
titre: Loi normale et échantillonnage
niveau: intermediaire
tags: [terminale, loi normale, gauss, échantillonnage, standardisation, tolérance]
ordre: 4
resume: La cloche de Gauss — la loi des processus industriels — la standardisation, et le passage de l'échantillon à la population (fluctuation).
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [probabilités conditionnelles et loi binomiale](probabilites-conditionnelles-binomiale.md) · [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : estimation et tests (F115, BUT) → MSP et capabilité (BUT) → fiabilité (BUT)

# Ce que la notion représente

Une machine qui usine ne donne pas toujours le même résultat : les cotes se répartissent **autour du réglage**, avec de petits écarts fréquents et de grands écarts rares. C'est la **courbe en cloche** de Gauss, le modèle de la plupart des processus d'usinage stables.

> **Programme** : la loi normale n'est plus au programme de la spécialité de Terminale générale (depuis 2020) ; on la retrouve en BUT (fiche F115). Ce cours fait le pont.

```mermaid
flowchart LR
    B["Courbe en cloche<br/>centrée en μ, largeur σ"] --> Z1["±1σ : 68 % des pièces"]
    B --> Z2["±2σ : 95 %"]
    B --> Z3["±3σ : 99,7 %<br/>= base des cartes de contrôle"]
```

> **À retenir** : μ dit *où est réglée* la machine, σ dit *à quel point elle vibre* autour de son réglage. Les zones ±1σ, ±2σ, ±3σ sont à connaître par cœur.

# La formule

$X \sim \mathcal{N}(\mu \,; \sigma^2)$ : $X$ suit la loi normale de moyenne $\mu$ et d'écart-type $\sigma$.

**Standardisation** (tout se ramène à la cloche standard) :

$$Z = \frac{X - \mu}{\sigma} \quad \sim \ \mathcal{N}(0 \,; 1) \qquad P(X \le a) = P\left(Z \le \frac{a - \mu}{\sigma}\right)$$

| Symbole | Signification | Remarque |
|---|---|---|
| $\mu$ | moyenne du processus | le réglage visé |
| $\sigma$ | écart-type du processus | la dispersion naturelle |
| $Z$ | valeur "en nombre d'écarts-types" | $Z = 2$ signifie "à 2σ au-dessus de la moyenne" |
| $X$ | variable **continue** | contrairement à la binomiale qui compte |

**Échantillonnage** : la moyenne $\bar{X}$ d'un échantillon de taille $n$ fluctue autour de $\mu$, avec une dispersion **réduite** :

$$\bar{X} \approx \mathcal{N}\left(\mu \,; \frac{\sigma^2}{n}\right) \qquad \sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

Plus l'échantillon est grand, plus sa moyenne est fiable — c'est ce $\sqrt{n}$ qui justifie de contrôler plus de pièces pour affiner une décision.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Binomiale : compter les<br/>défauts (1ère)"] --> N["Loi normale : mesurer<br/>une cote (Tle)"] --> E1["Estimation et tests<br/>(F115, BUT)"]
    N --> E2["Tolérancement : la cloche<br/>dans les limites IT"]
    E1 --> E3["MSP, capabilité,<br/>fiabilité (BUT)"]
```

La binomiale **comptait** (nombre de défectueuses) ; la loi normale **mesure** (valeur d'une cote en mm). Le pont entre les deux : quand $n$ est grand, les bâtons de la binomiale dessinent une cloche. Au BUT, on utilisera la loi normale pour **estimer** le réglage d'une machine à partir d'un échantillon, puis pour **décider** si le process est capable.

# Exemple travaillé

Une cote usinée suit $X \sim \mathcal{N}(25{,}00 \,; 0{,}01^2)$ (en mm). Le tolérancement est $[24{,}97 \,; 25{,}03]$.

1. Les limites sont à $\dfrac{25{,}03 - 25{,}00}{0{,}01} = 3$ σ de part et d'autre de la moyenne.
2. Donc $P(\text{conforme}) = P(-3 \le Z \le 3) \approx 0{,}9973$ : **99,73 % de pièces conformes**.
3. Sur 10 000 pièces, on attend environ $10\,000 \times 0{,}0027 \approx 27$ hors tolérance.

C'est exactement la logique des cartes de contrôle au BUT : les limites de contrôle seront placées à ±3σ, acceptant volontairement ~0,3 % de fausses alertes.

# Pièges classiques

> **Piège classique** : oublier de standardiser. On ne lit pas $P(X \le 25{,}03)$ directement sur la table : il faut d'abord calculer $Z = \frac{25{,}03 - \mu}{\sigma}$. Confondre $X$ et $Z$ est l'erreur la plus fréquente du chapitre.

> **Piège n°2** : écrire $\sigma$ là où il faut $\sigma/\sqrt{n}$. La dispersion **des pièces** est σ ; celle de la **moyenne d'un échantillon** est $\sigma/\sqrt{n}$. Sur une carte de contrôle de moyennes, ce sont les limites $\mu \pm 3\sigma/\sqrt{n}$ qu'on trace, pas $\mu \pm 3\sigma$.

> **Piège n°3** : croire que la cloche "justifie" n'importe quelle donnée. La loi normale suppose un processus **stable et centré** : une machine qui dérive dans le temps ne suit pas une loi normale fixe — et c'est justement ce que la MSP cherchera à détecter.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Standardiser et lire

$X \sim \mathcal{N}(100 \,; 4^2)$. Calculer $P(X \le 108)$ et $P(96 \le X \le 104)$.

**Solution**

1. $Z = \frac{108 - 100}{4} = 2$, donc $P(X \le 108) = P(Z \le 2) \approx 0{,}977$.
2. $96$ et $104$ sont à $Z = \pm 1$, donc $P(96 \le X \le 104) \approx 0{,}68$ (zone ±1σ).

## Exercice 2 — Tolérance et rebuts (exercice pivot : métrologie)

**Énoncé.** Un arbre doit être usiné à $\phi 20 \pm 0{,}06$ mm. Le processus produit $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$.

1. Quelle proportion de pièces est conforme ?
2. L'atelier produit 5 000 arbres par semaine : combien de rebuts espérer ?
3. Le réglage dérive et passe à $\mu = 20{,}04$ (σ inchangé). Recalculer la proportion conforme. Conclusion ?

**Solution**

1. Limites : $20 \pm 0{,}06 = \mu \pm 3\sigma$ → conforme ≈ 99,73 %.
2. Rebuts ≈ $5\,000 \times 0{,}0027 \approx 14$ arbres par semaine.
3. Désormais la limite haute est à $\frac{20{,}06 - 20{,}04}{0{,}02} = 1$σ et la basse à $\frac{19{,}94 - 20{,}04}{0{,}02} = -5$σ : $P(\text{conforme}) \approx P(Z \le 1) \approx 0{,}841$. **La proportion de rebuts passe de 0,27 % à ~16 % (≈ 800 arbres/semaine)** : un simple décalage de réglage — pas de dispersion supplémentaire — suffit à détruire la rentabilité. C'est le problème que la MSP détectera automatiquement.

# Ce qu'il faut retenir

- $X \sim \mathcal{N}(\mu \,; \sigma^2)$ : la loi des processus industriels stables.
- Zones : ±1σ = 68 %, ±2σ = 95 %, ±3σ = 99,7 %.
- Standardisation : $Z = \frac{X - \mu}{\sigma}$ — toute question se ramène à la cloche standard.
- Échantillonnage : $\sigma_{\bar{X}} = \sigma/\sqrt{n}$ — la moyenne d'un échantillon est plus fiable que les pièces individuelles.
- En GMP : proportion de conformité, impact d'une dérive de réglage, base de la MSP.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer en loi standard | $Z = \frac{X - \mu}{\sigma}$ | La formule |
| Estimer une proportion conforme | placer les limites IT en nombre de σ | Exemple travaillé |
| Compter les rebuts attendus | production × P(non conforme) | Exercice 2 |
| Fiabiliser une moyenne | $\sigma_{\bar{X}} = \sigma/\sqrt{n}$ | La formule |
| Détecter un décentrage | limites à ±3σ autour de μ | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Loi normale](https://www.youtube.com/results?search_query=yvan+monka+loi+normale+terminale)
- [Yvan Monka — Échantillonnage et fluctuation](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9chantillonnage+fluctuation)
- [Ilemaths — exercices sur la loi normale](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
