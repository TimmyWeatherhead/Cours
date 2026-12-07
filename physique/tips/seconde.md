---
titre: Tips physique Seconde : inertie, vitesse, vérins et loi d'Ohm
niveau: debutant
classe: Seconde
tags: [seconde, tips, astuces, principe d'inertie, vitesse instantanée, pression, vérin, loi d'Ohm]
ordre: 2
resume: Les réflexes de physique de Seconde : principe d'inertie, vitesse instantanée, force d'un vérin et loi d'Ohm, avec le contrôle à faire avant de rendre sa copie.
---

Fiche de réflexes : pour chaque notion, **l'astuce qui fait gagner du temps**, le **contrôle** à faire avant de rendre et le **piège** déjà vu en classe. Chaque tip renvoie au cours complet ; les calculs s'appuient sur les [tips de maths de Seconde](../../mathematiques/tips/seconde.md).

```mermaid
flowchart TB
    S["1 · Choisir<br/>le système"] --> B["2 · Faire le bilan<br/>des forces"]
    B --> C["3 · Calculer<br/>en unités SI"] --> V["4 · Vérifier le sens<br/>et l'ordre de grandeur"]
```

# Principe d'inertie et schéma des forces

- **Réflexe** : des forces qui se compensent donnent une vitesse **constante**, nulle ou pas. Un chariot qui roule droit à vitesse constante subit une somme de forces nulle. → [Principe d'inertie et schéma des forces](../fil-1-forces-equilibre/principe-inertie-forces.md)
- **Contrôle** : sur une pente, on projette le poids : $P \sin\alpha$ le long de la pente, $P \cos\alpha$ vers le support. À $\alpha = 0$, la première vaut 0 : le test du cas limite valide la projection.
- **Piège désamorcé** : « le mouvement continue parce que quelque chose pousse » est faux. Rien ne pousse un objet à vitesse constante ; le moteur compense seulement les frottements.

# Vitesse instantanée et vecteur vitesse

- **Réflexe** : la vitesse instantanée est la pente de la courbe $x(t)$ ; une droite indique une vitesse constante, une courbe une vitesse qui varie. → [Vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md)
- **Contrôle** : le signe dit le sens. Vitesse positive : la pièce avance ; négative : elle recule ; nulle : elle s'arrête, souvent pour repartir dans l'autre sens.
- **Astuce** : l'aire sous la courbe $v(t)$ donne la distance parcourue, première idée de l'intégrale.

# Pression d'un gaz et force d'un vérin

- **Réflexe** : $F = p \times S$ avec $p$ en N/mm² et $S$ en mm² : 6 bar = 0,6 N/mm², donc un vérin de 50 mm pousse $0{,}6 \times 1\,963{,}5 \approx 1\,178$ N. → [Pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md)
- **Contrôle** : en rentrée, l'air pousse sur la face annulaire, autour de la tige : la force est plus petite qu'en sortie.
- **Piège désamorcé** : le manomètre lit une pression **relative**, au-dessus de l'atmosphère ; c'est elle qui donne la force du vérin.

# Tension, courant et loi d'Ohm

- **Réflexe** : la loi d'Ohm s'applique à un dipôle à la fois, avec sa tension et son courant : $U = R \times I$. → [Loi d'Ohm, puissance et énergie électriques](../fil-5-electricite-signaux/tension-courant-ohm.md)
- **Contrôle** : la puissance vaut $P = U \times I$ et l'énergie $E = P \times t$ ; 1 kWh = 3,6 MJ.
- **Piège désamorcé** : en dérivation, la résistance équivalente est plus petite que la plus petite des résistances. Un résultat plus grand signale une addition faite comme en série.

# Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Inertie | vitesse constante, somme des forces nulle ? |
| Projection sur une pente | cas $\alpha = 0$ vérifié ? |
| Vitesse instantanée | signe cohérent avec le sens du mouvement ? |
| Force d'un vérin | 1 bar = 0,1 N/mm², bonne face du piston ? |
| Loi d'Ohm | une seule résistance à la fois ? |

# Ressources et liens

- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
