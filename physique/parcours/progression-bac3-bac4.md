---
titre: Progression · Bac+3 et Bac+4
niveau: expert
tags: [parcours, progression, licence, master]
ordre: 5
resume: Palier 4 : les cours de physique de licence et de master, de la quantité de mouvement aux équations de Navier-Stokes, avec ce qui vient avant, ce qui suit, l'outil de maths et l'exercice pivot de chaque cours.
---

> Objectif du palier : **modéliser**. Les lois ne sont plus seulement appliquées : on les démontre à partir des équations générales, puis on en tire une décision d'atelier, une pompe, un réglage, une tolérance.
>
> Ordre conseillé : avancer classe par classe en passant d'un fil à l'autre, plutôt que de finir un fil avant d'ouvrir le suivant.

```mermaid
flowchart TB
    subgraph F8["Fil 8"]
        N0["Quantité de mouvement d'un<br/>fluide, efforts sur les<br/>coudes et les jets,<br/>pompe sur son réseau<br/>Bac+3"]
        N1["Équations de Navier-Stokes, écoulements<br/>de Couette et de<br/>Poiseuille, couche limite<br/>Bac+4"]
    end
    N0 --> N1
    click N0 href "../fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md"
    click N1 href "../fil-8-mecanique-fluides/navier-stokes-poiseuille-couche-limite.md"
```

# Quantité de mouvement d'un fluide, efforts sur les coudes et les jets, pompe sur son réseau *(fil 8, BAC+3)*

- **Cours** : [Quantité de mouvement d'un fluide, efforts sur les coudes et les jets, pompe sur son réseau](../fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md)
- **Vient de** : [fluides réels et pertes de charge](../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md) (BUT), [Bernoulli](../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md) (BUT), [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) (BUT)
- **Outil maths** : [vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md)
- **Sert à** : le dimensionnement des supports de tuyauterie, le choix et le réglage d'une pompe, [les équations de Navier-Stokes](../fil-8-mecanique-fluides/navier-stokes-poiseuille-couche-limite.md) (BAC+4)
- **Formule clé** :

$$\sum F = \rho Q (v_2 - v_1)$$

- **Exercice pivot, choisir et régler la pompe d'arrosage** : La pompe A ne donne que 68,2 L/min ; la pompe B donne 75,1 L/min sous 14,36 m et absorbe 321 W, avec un moteur de 0,37 kW. Avec un variateur à 2 809 tr/min, elle donne juste 72,4 L/min et n'absorbe que 291 W.

# Équations de Navier-Stokes, écoulements de Couette et de Poiseuille, couche limite *(fil 8, BAC+4)*

- **Cours** : [Équations de Navier-Stokes, écoulements de Couette et de Poiseuille, couche limite](../fil-8-mecanique-fluides/navier-stokes-poiseuille-couche-limite.md)
- **Vient de** : [quantité de mouvement, pompe et réseau](../fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md) (BAC+3), [fluides réels et pertes de charge](../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md) (BUT)
- **Outil maths** : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md)
- **Sert à** : la lubrification des guidages et des paliers, les fuites des composants hydrauliques, la simulation numérique des écoulements
- **Formule clé** :

$$Q = \pi R^4 \Delta p / (8 \mu L)$$

- **Exercice pivot, la dérive de la presse** : Avec 20 µm de jeu, la presse dérive de 16,0 mm/min et chauffe l'huile de 25 W ; pour tenir 5 mm/min, le jeu radial doit rester sous 13,6 µm, ou il faut un joint. À froid, l'huile visqueuse masque le défaut : 1,84 mm/min seulement.
