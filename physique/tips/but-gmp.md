---
titre: Tips physique BUT GMP : les réflexes du mécanicien
niveau: avance
classe: BAC+2
tags: [but-gmp, tips, astuces, statique, torseurs, dynamique, bilans de puissance, moteurs, asservissements, thermique, hydraulique]
ordre: 5
resume: Les réflexes de physique du BUT GMP : statique par torseurs, cinématique et dynamique, bilans de puissance, moteurs, asservissements, thermique et hydraulique, avec le contrôle à faire avant de rendre.
---

Fiche de réflexes : pour chaque notion, **l'astuce qui fait gagner du temps**, le **contrôle** à faire avant de rendre et le **piège** déjà vu en cours. Chaque tip renvoie au cours complet ; les calculs s'appuient sur les [tips de maths du BUT](../../mathematiques/tips/but-gmp.md).

```mermaid
flowchart TB
    I["1 · Isoler<br/>le système"] --> T["2 · Torseurs<br/>au même point"]
    T --> E["3 · Écrire<br/>les équations"] --> V["4 · Vérifier<br/>unités et hyperstatisme"]
```

# Statique du solide

- **Réflexe** : isoler, puis nommer chaque liaison avec ses inconnues ; elles sortent de la liaison, pas de l'imagination. → [Statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md)
- **Contrôle** : compter avant de résoudre, 3 équations en plan, 6 dans l'espace. Plus d'inconnues que d'équations : le système est hyperstatique.
- **Astuce** : écrire les moments au point où passent le plus d'inconnues ; elles disparaissent de l'équation. → [Torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)

# Cinématique et dynamique

- **Réflexe** : dans un solide, les vitesses se transportent : $\vec{V}_B = \vec{V}_A + \overrightarrow{BA} \wedge \vec{\Omega}$. → [Cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md)
- **Contrôle** : on convertit en rad/s : 1 000 tr/min valent $1\,000 \times 2\pi / 60 \approx 104{,}7$ rad/s.
- **Astuce** : en rotation, $\sum M_\Delta = J_\Delta \, \ddot{\theta}$ ; une pièce deux fois plus grande en diamètre a une inertie seize fois plus grande à épaisseur égale, car $J = m R^2 / 2$ et $m$ croît comme $R^2$. → [Dynamique du solide](../fil-2-mouvement/dynamique-solide.md)

# Bilans de puissance et moteurs

- **Réflexe** : dessiner la chaîne de puissance, du réseau à l'outil, et remonter en **divisant** par chaque rendement. → [Bilans de puissance et choix d'un moteur](../fil-3-energie-puissance/energetique-bilans-puissance.md)
- **Contrôle** : $C = P_u / \omega$ avec $\omega$ en rad/s ; un couple calculé avec des tr/min est faux d'un facteur 9,55.
- **Astuce** : pour un moteur asynchrone, $n_s = 60 \, f / p$ et le glissement $g = (n_s - n) / n_s$ reste de quelques pour cent. → [Moteurs électriques et chaîne d'énergie](../fil-5-electricite-signaux/electromecanique-moteurs.md)

# Asservissements

- **Réflexe** : dessiner la boucle avant de calculer : consigne, comparateur, correcteur, actionneur, procédé, capteur. L'erreur vaut consigne moins mesure. → [Asservissements et régulation](../fil-5-electricite-signaux/asservissements.md)
- **Contrôle** : un correcteur proportionnel seul laisse une erreur ; le terme intégral l'annule.
- **Piège désamorcé** : augmenter le gain accélère la réponse, puis la fait osciller ; on vérifie la stabilité avant de pousser le réglage.

# Thermique

- **Réflexe** : l'équilibre d'une machine vaut $\theta_{\text{air}} + P / (h S)$ et elle l'atteint en trois constantes de temps $\tau = m c / (h S)$. → [Chaleur et transferts thermiques](../fil-6-thermique/chaleur-transferts.md)
- **Contrôle** : le rayonnement se calcule en kelvins, jamais en degrés Celsius.
- **Astuce** : une cote se définit à 20 °C ; on corrige la lecture, puis on compte l'incertitude qui reste, $u = a / \sqrt{3}$ pour une borne. → [Incertitude thermique de mesure](../fil-6-thermique/incertitude-thermique-mesure.md)

# Hydraulique

- **Réflexe** : $P$ (kW) $= p$ (bar) $\times Q$ (L/min) $/ 600$ : 120 bar sous 15 L/min font 3 kW. → [Puissance hydraulique et vérins](../fil-7-fluides/puissance-hydraulique-verins.md)
- **Contrôle** : toute chute de pression traversée par un débit devient de la chaleur, $\Delta p \times Q$ ; un limiteur qui renvoie 15 L/min sous 120 bar chauffe l'huile de 3 kW.

# Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Statique | inconnues comptées, moments au bon point ? |
| Vitesse angulaire | tr/min convertis en rad/s ? |
| Chaîne de puissance | on divise par les rendements en remontant ? |
| Asservissement | boucle dessinée, erreur = consigne − mesure ? |
| Thermique | kelvins pour le rayonnement, 20 °C pour les cotes ? |
| Hydraulique | règle des 600, pertes $\Delta p \times Q$ comptées ? |

# Ressources et liens

- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
