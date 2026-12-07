---
titre: Tips physique Terminale : frottement, pente, rendement, signaux, chaleur et débit
niveau: intermediaire
classe: Terminale
tags: [terminale, tips, astuces, frottement, plan incliné, rendement, signaux sinusoïdaux, dilatation, débit]
ordre: 4
resume: Les réflexes de physique de Terminale : adhérence ou glissement, projection sur une pente, rendement d'une chaîne, signal sinusoïdal, dilatation et débit, avec le contrôle à faire avant de rendre.
---

Fiche de réflexes : pour chaque notion, **l'astuce qui fait gagner du temps**, le **contrôle** à faire avant de rendre et le **piège** déjà vu en classe. Chaque tip renvoie au cours complet ; les calculs s'appuient sur les [tips de maths de Terminale](../../mathematiques/tips/terminale.md).

```mermaid
flowchart TB
    M["1 · Modéliser<br/>contact, bilan, signal"] --> P["2 · Projeter<br/>ou décomposer"]
    P --> C["3 · Calculer"] --> R["4 · Compter<br/>les pertes"]
```

# Frottement et adhérence

- **Réflexe** : décider d'abord du régime. En adhérence, la pièce ne glisse pas et $T \leq f \times N$ : $T$ s'ajuste à l'équilibre. En glissement, $T = f \times N$. → [Frottement et adhérence](../fil-1-forces-equilibre/frottement-adherence.md)
- **Contrôle** : en adhérence, un $T$ calculé plus petit que $f \, N$ est normal ; l'égalité n'est obligatoire qu'en glissement.
- **Astuce** : si la force de contact reste dans le cône de frottement, d'angle $\varphi$ avec $\tan \varphi = f$, la pièce tient : c'est le réflexe des brides.

# Mouvement dans le champ de pesanteur et plan incliné

- **Réflexe** : on décompose en deux mouvements indépendants, uniforme à l'horizontale et uniformément accéléré à la verticale. → [Mouvement dans le champ de pesanteur et sur un plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md)
- **Astuce** : sur une pente d'angle $\alpha$, $m g \sin\alpha$ entraîne la pièce le long de la pente et $m g \cos\alpha$ la plaque contre le support.
- **Contrôle** : à $\alpha = 0$, $\sin 0 = 0$ et $\cos 0 = 1$ : rien ne glisse et tout le poids appuie.

# Puissance et rendement

- **Réflexe** : $P = C \, \omega$ avec $\omega$ en rad/s : 1 500 tr/min valent $1\,500 \times 2\pi / 60 \approx 157$ rad/s. → [Puissance, couple et rendement](../fil-3-energie-puissance/puissance-rendement.md)
- **Astuce** : les rendements d'une chaîne se multiplient : trois étages à 0,9 donnent $0{,}9^3 \approx 0{,}73$.
- **Contrôle** : le bilan doit se fermer, $P_{\text{absorbée}} = P_{\text{utile}} + \sum P_{\text{pertes}}$, et le rendement reste inférieur à 1.

# Signaux sinusoïdaux

- **Réflexe** : un signal sinusoïdal se décrit par trois nombres, amplitude, fréquence et phase : $u(t) = U_{\max} \sin(\omega t + \varphi)$ avec $\omega = 2\pi f$. → [Signaux sinusoïdaux et courant alternatif](../fil-5-electricite-signaux/signaux-sinusoidaux.md)
- **Contrôle** : $U_{\text{eff}} = U_{\max} / \sqrt{2}$ vaut pour un sinus seulement ; un signal carré ou triangulaire a un autre facteur.
- **Astuce** : 230 V efficaces correspondent à une crête de $230 \sqrt{2} \approx 325$ V.

# Dilatation thermique

- **Réflexe** : $\Delta L = \alpha \, L \, \Delta\theta$ : 300 mm d'acier chauffés de 10 °C s'allongent de $12 \times 10^{-6} \times 300 \times 10 = 0{,}036$ mm. → [Dilatation thermique](../fil-6-thermique/dilatation-thermique.md)
- **Contrôle** : le résultat a l'unité de $L$ ; on compare toujours $\Delta L$ à la tolérance de la cote.

# Débit et continuité

- **Réflexe** : $Q = S \times v$ ; 15 L/min valent $2{,}5 \times 10^{-4}$ m³/s. → [Débit et continuité](../fil-7-fluides/debit-continuite.md)
- **Contrôle** : un diamètre divisé par 2 multiplie la vitesse par 4, à débit égal.
- **Astuce** : la durée d'une course de vérin vaut $S \, d / Q$ : le débit fixe le temps de cycle, la pression fixe la force.

# Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Frottement | adhérence ou glissement identifié ? |
| Plan incliné | sinus le long de la pente, cosinus vers le support ? |
| Puissance | $\omega$ en rad/s, rendement inférieur à 1 ? |
| Signal | $\sqrt{2}$ réservé au sinus ? |
| Dilatation | $\Delta L$ comparé à la tolérance ? |
| Débit | L/min convertis en m³/s ? |

# Ressources et liens

- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
