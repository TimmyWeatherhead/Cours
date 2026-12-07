---
titre: Tips physique Première : Newton, énergie, Hooke, capteurs et fluides
niveau: intermediaire
classe: Première
tags: [premiere, tips, astuces, lois de Newton, chute libre, énergie, loi de Hooke, capteurs, pression hydrostatique]
ordre: 3
resume: Les réflexes de physique de Première : lois de Newton, mouvement uniformément accéléré, travail et énergie, loi de Hooke, capteurs et statique des fluides, avec le contrôle à faire avant de rendre.
---

Fiche de réflexes : pour chaque notion, **l'astuce qui fait gagner du temps**, le **contrôle** à faire avant de rendre et le **piège** déjà vu en classe. Chaque tip renvoie au cours complet ; les calculs s'appuient sur les [tips de maths de Première](../../mathematiques/tips/premiere.md).

```mermaid
flowchart TB
    S["1 · Système<br/>et repère"] --> F["2 · Bilan<br/>des forces"]
    F --> N["3 · Projeter<br/>sur chaque axe"] --> V["4 · Vérifier<br/>les signes"]
```

# Lois de Newton et équilibre

- **Réflexe** : dessiner le repère **avant** de projeter ; chaque force se projette avec son signe. → [Lois de Newton et équilibre d'un solide](../fil-1-forces-equilibre/lois-newton-equilibre.md)
- **Astuce** : l'action et la réaction s'exercent sur **deux corps différents** ; elles ne figurent jamais dans le même bilan.
- **Piège désamorcé** : la réaction normale est perpendiculaire au support ; une composante le long du support est un frottement.

# Mouvement uniformément accéléré et chute libre

- **Réflexe** : l'orientation de l'axe fixe tous les signes. Axe vers le haut : $v(t) = v_0 - g \, t$ ; axe vers le bas, départ arrêté : $v(t) = g \, t$. → [Mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md)
- **Astuce** : sans la durée, on utilise $v^2 - v_0^2 = 2 \, a \, (x - x_0)$, qui relie directement vitesse et distance.
- **Contrôle** : au sommet d'un lancer vertical, la vitesse est nulle mais l'accélération vaut toujours $g$.

# Travail et énergie

- **Réflexe** : $W = F \, d \cos\theta$ ; une force perpendiculaire au déplacement ne travaille pas. → [Travail d'une force et énergie potentielle](../fil-3-energie-puissance/travail-energie.md)
- **Astuce** : le bilan d'énergie donne une vitesse sans passer par $v(t)$ : $\Delta E_c$ égale la somme des travaux. → [Énergie cinétique et conservation](../fil-3-energie-puissance/energie-cinetique-potentielle.md)
- **Contrôle** : sans frottement, $E_c + E_{pp}$ reste constante ; une énergie qui disparaît signale un frottement oublié.
- **Piège désamorcé** : on convertit les grammes en kilogrammes et les centimètres en mètres avant $E_c = m \, v^2 / 2$.

# Loi de Hooke et traction

- **Réflexe** : $F = k \times \Delta L$ pour un ressort, $\sigma = E \times \varepsilon$ pour une barre, tant qu'on reste sous la limite élastique. → [Loi de Hooke et essai de traction](../fil-4-matiere-contrainte/hooke-traction.md)
- **Contrôle** : $\sigma = F / S$ en N/mm² donne des MPa ; on compare toujours à $R_e$ avec une marge.
- **Astuce** : deux ressorts en parallèle ajoutent leurs raideurs ; en série, ce sont les inverses des raideurs qui s'ajoutent.

# Capteurs et chaîne de mesure

- **Réflexe** : la caractéristique $U = a \times x + b$ ; la sensibilité $a$ a une unité, par exemple mV/°C. → [Capteurs, chaîne de mesure et incertitude](../fil-5-electricite-signaux/capteurs-mesure.md)
- **Contrôle** : on vérifie l'étendue de mesure avant le montage ; au-delà, le capteur donne une valeur fausse ou se détériore.
- **Astuce** : la moyenne de $N$ mesures a une incertitude $s / \sqrt{N}$ : quatre mesures divisent l'incertitude par 2.

# Pression et statique des fluides

- **Réflexe** : on calcule en pascals et en mètres carrés : 120 bar sur un piston de 100 mm donnent $12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94{,}2$ kN. → [Pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md)
- **Contrôle** : dans $p = \rho \, g \, h$, $h$ se mesure sous la surface libre ; l'huile ajoute 0,088 bar par mètre.
- **Piège désamorcé** : la poussée d'Archimède dépend du volume immergé, pas de la profondeur.

# Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Projections de Newton | repère dessiné, signes cohérents ? |
| Chute libre | $a = g$, même au sommet ? |
| Bilan d'énergie | $E_c + E_{pp}$ constante, ou frottement chiffré ? |
| Hooke | sous la limite élastique ? |
| Capteur | étendue et unité de la sensibilité ? |
| Force pressante | pression en Pa, surface en m² ? |

# Ressources et liens

- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
