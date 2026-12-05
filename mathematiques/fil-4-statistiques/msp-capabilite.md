---
titre: MSP et capabilité : piloter la production par les statistiques
niveau: avance
tags: [but-gmp, MSP, capabilité, Cp, Cpk, carte de contrôle, tolérancement]
ordre: 6
resume: Cartes de contrôle et capabilité (Cp, Cpk) — la mise en production de tout le fil rouge 4 : décider en continu si le process est capable et centré.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [estimation et tests (F115)](estimation-tests-hypothese.md) · **Sert à** : tolérancement statistique, plans de surveillance, fiabilité (BUT) · (MSP = Maîtrise Statistique des Procédés, ou SPC en anglais)

# Ce que la notion représente

La MSP répond à deux questions en production :

1. **La machine est-elle capable ?** (avant et pendant la production) — la dispersion naturelle du process tient-elle dans la tolérance ?
2. **La machine dérive-t-elle ?** (pendant la production) — les moyennes successives restent-elles dans les limites de contrôle ?

```mermaid
flowchart LR
    subgraph Capa["Capabilité : la cloche dans les limites"]
        A1["Capable : 6σ < IT<br/>cloche entièrement dans l'IT"]
        A2["Non capable : 6σ > IT<br/>la cloche déborde → rebuts"]
    end
    subgraph Carte["Carte de contrôle : surveiller la moyenne"]
        C1["points x̄ dans les limites<br/>UCL / LCL : process sous contrôle"]
        C2["points qui sortent ou dérivent :<br/>alerter AVANT les rebuts"]
    end
    D["Capable ≠ centré :<br/>on juge la dispersion (Cp),<br/>puis le centrage (Cpk)"] --- Capa
    D --- Carte
```

> **À retenir** : la capabilité juge la **dispersion**, la carte de contrôle surveille le **centrage dans le temps**. Les deux ensemble = piloter par les statistiques plutôt que par les rebuts.

# La formule

**Capabilité** (IT = intervalle de tolérance, $\text{IT}_{\max} - \text{IT}_{\min}$) :

$$C_p = \frac{\text{IT}}{6\sigma} \qquad C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ; \ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right) \qquad \text{exigence usuelle : } C_p \ge 1{,}33 \text{ et } C_{pk} \ge 1{,}33$$

**Carte de contrôle de moyennes** (échantillons de taille $n$ prélevés régulièrement) :

$$CL = \mu \qquad UCL = \mu + 3\frac{\sigma}{\sqrt{n}} \qquad LCL = \mu - 3\frac{\sigma}{\sqrt{n}}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $C_p$ | capabilité **potentielle** | ne voit que la dispersion |
| $C_{pk}$ | capabilité **réelle** | tient compte du décentrage ; $C_{pk} \le C_p$ toujours |
| $\mu$, $\sigma$ | réglage et dispersion du process | estimés sur échantillon (F115) |
| $UCL$ / $LCL$ | limites haute/basse de contrôle | à ±3σ/√n : 0,27 % de fausses alertes |
| $n$ | taille des échantillons de contrôle | souvent 5 pièces |

La lecture des limites à ±3σ vient directement de la loi normale : 99,7 % des moyennes d'échantillons d'un process stable y restent — un point qui sort est donc un **signal**, pas une fatalité.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Statistiques descriptives<br/>(3ème)"] --> Q["Loi normale<br/>(Tle)"] --> R["Estimation et tests<br/>(F115)"] --> N["MSP et capabilité"] --> E1["Tolérancement statistique,<br/>plans de surveillance"]
    N --> E2["Fiabilité : la même logique<br/>appliquée au temps"]
```

C'est **l'aboutissement du fil rouge 4** : la moyenne et l'écart-type du collège, la cloche de Gauss du lycée et les tests de la fiche F115 se combinent en un outil qui tourne **tous les jours sur la ligne de production**. La fiabilité, maillon suivant, applique la même idée au temps au lieu de la cote.

# Exemple travaillé

Cote 25 ± 0,05 (IT = 0,10 mm). Machine produisant $\mu = 25{,}01$ mm, $\sigma = 0{,}012$ mm.

1. $C_p = \dfrac{0{,}10}{6 \times 0{,}012} = \dfrac{0{,}10}{0{,}072} \approx 1{,}39 \ge 1{,}33$ : la dispersion est acceptable.
2. $C_{pk} = \min\left(\dfrac{25{,}05 - 25{,}01}{0{,}036} \ ; \ \dfrac{25{,}01 - 24{,}95}{0{,}036}\right) = \min(1{,}11 \ ; \ 1{,}67) \approx 1{,}11 < 1{,}33$ : **décentrée**.
3. Conclusion : capable en dispersion mais décentrée — on **recentre** (décalage du zéro de −0,01 mm), ce qui remontera $C_{pk}$ à $C_p \approx 1{,}39$ sans toucher à la machine.

# Pièges classiques

> **Piège classique** : juger une machine sur $C_p$ seul. $C_p = 1{,}39$ dans l'exemple ci-dessus alors que la machine produit des rebuts par décentrage. **Toujours calculer $C_{pk}$** : c'est lui qui intègre le centrage.

> **Piège n°2** : confondre limites de **tolérance** et limites de **contrôle**. L'IT vient du dessin (client) ; les limites de contrôle UCL/LCL viennent du process ($\pm 3\sigma/\sqrt{n}$). Une carte de contrôle n'a jamais à porter les tolérances : elle surveille la stabilité, pas la conformité pièce par pièce.

> **Piège n°3** : calculer la capabilité sur un process **non stable**. Si la carte de contrôle montre des points hors limites, σ n'a pas de sens : il faut d'abord éliminer la cause de dérive, puis mesurer. La capabilité suppose la stabilité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Carte de contrôle : détecter la dérive

Sur une carte de moyennes ($n = 5$, $\mu = 30{,}00$, $\sigma = 0{,}04$), les moyennes successives des échantillons sont : 30,01 · 30,00 · 30,02 · 30,03 · 30,05 · 30,08.

1. Calculer UCL et LCL.
2. Que constate-t-on ? Que faut-il faire ?

**Solution**

1. $\sigma_{\bar{X}} = 0{,}04/\sqrt{5} \approx 0{,}018$ ; $UCL = 30{,}00 + 3 \times 0{,}018 = 30{,}054$ ; $LCL = 29{,}946$.
2. Le dernier point, 30,08, sort de l'UCL ; mais la carte alertait déjà avant : six moyennes qui montent d'affilée forment une **tendance**, signal reconnu même sans point hors limites. C'est une **dérive vers le haut**, probablement l'usure de l'outil. On arrête et on corrige **avant** de produire des hors-tolérance : la carte a joué son rôle d'alerte précoce.

## Exercice 2 — Choix d'une machine pour un tolérancement serré (exercice pivot)

**Énoncé.** Cote 40 ± 0,03 mm (IT = 0,06 mm). Deux machines proposées :

- Machine A : $\sigma = 0{,}008$ mm, réglage centré ($\mu = 40{,}000$)
- Machine B : $\sigma = 0{,}004$ mm, réglage décalé ($\mu = 40{,}015$)

1. Calculer $C_p$ et $C_{pk}$ des deux machines.
2. Lequel faut-il choisir ? Peut-on corriger son défaut ?
3. Que devient $C_{pk}$ de la machine retenue après correction ?

**Solution**

1. A : $C_p = 0{,}06/0{,}048 = 1{,}25$ ; $C_{pk} = 1{,}25$ (centrée). B : $C_p = 0{,}06/0{,}024 = 2{,}5$ ; $C_{pk} = \min\left(\frac{40{,}03-40{,}015}{0{,}012} \,; \frac{40{,}015-39{,}97}{0{,}012}\right) = \min(1{,}25 \,; 3{,}75) = 1{,}25$.
2. Les deux affichent $C_{pk} = 1{,}25 < 1{,}33$, mais pour des raisons opposées : A est **trop dispersée** (défaut structurel), B est deux fois **moins** dispersée et seulement **décentrée**. On choisit **B** : son défaut se règle, celui de A non.
3. Après recentrage ($\mu = 40{,}000$) : $C_{pk}(B) = C_p = 2{,}5 \gg 1{,}33$ — machine très capable. **Le réflexe GMP : $C_p$ juge la machine, $C_{pk}$ juge le réglage.**

# Ce qu'il faut retenir

- $C_p = \text{IT}/6\sigma$ (dispersion) ; $C_{pk} \le C_p$ (dispersion **et** centrage) ; exigence 1,33.
- Carte de contrôle : $UCL/LCL = \mu \pm 3\sigma/\sqrt{n}$ ; un point hors limite = signal d'action.
- Capabilité ⟹ process stable d'abord, mesuré ensuite.
- Image mentale : la cloche de Gauss placée dans les limites de tolérance.
- En GMP : l'outil quotidien du responsable qualité — décider avant les rebuts.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Juger la dispersion d'un process | $C_p = \text{IT}/6\sigma$ | La formule |
| Juger dispersion + centrage | $C_{pk} = \min\left(\frac{\text{IT}_{\max}-\mu}{3\sigma} ; \frac{\mu-\text{IT}_{\min}}{3\sigma}\right)$ | La formule |
| Poser des limites de surveillance | $\mu \pm 3\sigma/\sqrt{n}$ | La formule |
| Détecter une dérive | points ou tendance sur la carte de contrôle | Exercice 1 |
| Choisir entre deux machines | comparer $C_p$ (structure) puis $C_{pk}$ (réglage) | Exercice 2 |

# Ressources et liens

- [YouTube — capabilité Cp Cpk](https://www.youtube.com/results?search_query=capabilit%C3%A9+Cp+Cpk+msp+qualit%C3%A9)
- [YouTube — carte de contrôle MSP](https://www.youtube.com/results?search_query=carte+de+contr%C3%B4le+msp+tutoriel)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
