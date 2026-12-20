---
titre: Carte des méthodes par domaine d'étude
niveau: debutant
tags: [transversal, parcours, choix]
ordre: 1
resume: Le schéma principal du site : quelle méthode de management de projet choisir selon le domaine — R&D, conception industrielle, production, maintenance, informatique, IA, biotech, finance, métrologie, investissement.
---

# Les 3 axes qui décident

Une méthode ne se choisit pas par mode mais par la nature du risque dominant du domaine. Trois questions suffisent :

1. **L'incertitude du besoin** : le besoin se découvre en avançant (R&D) ou se spécifie avant de faire (CAPEX) ? Plus il est incertain, plus le pilotage doit être itératif.
2. **Le poids réglementaire** : GxP, aéronautique, ISO 17025, normes produit ? Plus il est lourd, plus la traçabilité prédictive (exigences, validation documentaire, jalons) s'impose — même sur un contenu agile.
3. **La nature du flux** : un projet borné (une ligne à installer) se pilote en phases ; un flux permanent d'interruptions (maintenance, support, data science) se pilote en limites de WIP.

# Le schéma principal

![Carte des méthodes de management de projet par domaine : quatre familles colorées (exploration et innovation en bleu, produit et conception en violet, flux et exploitation en vert, infrastructure et investissement en orange) avec pour chacun des seize domaines la méthode principale et les compléments ; transversal en dessous : portefeuille, EVM et cycle de vie](img/carte-methodes.svg)

# La même carte en tableau

| Domaine | Méthode principale | Compléments | Cours du site |
|---|---|---|---|
| R&D fondamentale | Lean Startup, test and learn | PoC, portefeuille allégé | [MVP et PoC](../fil-2-agilite/mvp-poc.md) |
| IA / data science | Kanban + expérimentation | MVP, A/B tests | [Kanban](../fil-2-agilite/kanban.md), [MVP et PoC](../fil-2-agilite/mvp-poc.md) |
| R&D finance | MVP + sprints analytiques | Design Thinking | [MVP et PoC](../fil-2-agilite/mvp-poc.md) |
| Biotech — recherche | Stage-Gate réglementaire | Plans d'expériences (DOE) | [Stage-Gate](../fil-1-predictif/stage-gate.md) |
| Conception industrielle | Cycle en V + Stage-Gate | Ingénierie système | [Cycle en V](../fil-1-predictif/cycle-en-v.md), [Stage-Gate](../fil-1-predictif/stage-gate.md) |
| R&D industrielle (matériaux, mécanique, chimie) | Stage-Gate + DOE | DMAIC sur les essais | [Stage-Gate](../fil-1-predictif/stage-gate.md), [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md) |
| Produit connecté (hard + soft) | Approche hybride | V pour le hard, Scrum pour le soft | [Approches hybrides](../fil-4-pilotage/hybrides.md) |
| Biotech — développement (GxP) | Stage-Gate + validation documentaire | Cycle en V des exigences | [Stage-Gate](../fil-1-predictif/stage-gate.md), [Cycle en V](../fil-1-predictif/cycle-en-v.md) |
| Développement produit logiciel | Scrum → Scrumban | MVP, Kanban | [Scrum](../fil-2-agilite/scrum.md), [Scrumban](../fil-2-agilite/scrumban.md) |
| Production — amélioration | Lean, Kaizen | Six Sigma (DMAIC), TPM | [Lean](../fil-3-qualite-lean/lean.md), [Kaizen](../fil-3-qualite-lean/kaizen.md) |
| Maintenance industrielle | TPM + Kanban des ordres | CCPM pour les arrêts | [Kanban](../fil-2-agilite/kanban.md), [Lean](../fil-3-qualite-lean/lean.md) |
| Métrologie | Prédictif documentaire + DMAIC | Cartes de contrôle | [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md) |
| Développement d'outillage | Waterfall court | Kanban atelier, SMED | [Waterfall](../fil-1-predictif/waterfall-chemin-critique.md), [Kaizen](../fil-3-qualite-lean/kaizen.md) |
| Développement informatique — SI | Scrum / Kanban, SAFe à l'échelle | PRINCE2 pour la gouvernance | [Scrum](../fil-2-agilite/scrum.md), [SAFe](../fil-2-agilite/safe.md) |
| Acquisition de moyens industriels (CAPEX) | Waterfall + chemin critique | EVM, PRINCE2 | [Waterfall](../fil-1-predictif/waterfall-chemin-critique.md), [EVM](../fil-4-pilotage/evm.md) |
| Chantiers / génie civil | Waterfall + EVM | PRINCE2 | [Waterfall](../fil-1-predictif/waterfall-chemin-critique.md), [EVM](../fil-4-pilotage/evm.md) |
| **Tous domaines** | **Portefeuille + EVM + cycle de vie** | — | [Portefeuille](../fil-4-pilotage/portefeuille.md), [EVM](../fil-4-pilotage/evm.md), [Cycle de vie](../fil-1-predictif/cycle-de-vie.md) |

# Vue d'ensemble Mermaid

```mermaid
flowchart TB
    A["Incertitude du besoin<br/>élevée ?"] -- "oui" --> B["Famille 1<br/>exploration"]
    A -- "non" --> C["Le besoin se<br/>spécifie ?"]
    C -- "oui, réglementaire" --> D["Famille 2<br/>produit et conception<br/>cycle en V, Stage-Gate"]
    C -- "flux continu" --> E["Famille 3<br/>flux et exploitation<br/>Lean, Kanban, TPM"]
    C -- "contractuel" --> F["Famille 4<br/>infrastructure<br/>Waterfall, EVM"]
    B --> G["Portefeuille + EVM<br/>au-dessus de tout"]
    D --> G
    E --> G
    F --> G
```

# Arbre de décision étendu : du contexte à la méthode

Deux questions après la famille : **le besoin est-il apprenable** (on découvre en faisant) et **le projet est-il répété** (on en refaira un semblable) ? Elles affinent le choix de méthode principale.

```mermaid
flowchart TB
    A["Votre projet"] --> B["Le besoin est-il<br/>apprenable ?"]
    B -- "oui" --> C["MVP ou PoC<br/>pour cadrer"]
    C --> D["Volume d'équipes ?"]
    B -- "non" --> E["Exigences<br/>stables ?"]
    E -- "oui" --> F["Cycle en V<br/>+ chemin critique"]
    E -- "volatiles" --> G["Hybride<br/>W-S-F par lots"]
    D -- "1 équipe" --> H["Scrum<br/>ou Kanban si flux"]
    D -- "plusieurs" --> I["Scrum + SAFe<br/>ou Nexus"]
    F --> J["Ajouter : estimation,<br/>risques, contrats"]
    G --> J
    H --> J
    I --> J
    J --> K["Toujours : portefeuille,<br/>EVM, OKR"]
```

- **Apprenable + 1 équipe** : Scrum, avec Kanban si les demandes arrivent en flux. Voir [Scrum](../fil-2-agilite/scrum.md), [Kanban](../fil-2-agilite/kanban.md).
- **Apprenable + plusieurs équipes** : SAFe ou Nexus. Voir [SAFe](../fil-2-agilite/safe.md) et [Concepts liés](concepts-lies.md).
- **Non apprenable + exigences stables** : cycle en V, chemin critique, contrats forfaitaires. Voir [Cycle en V](../fil-1-predictif/cycle-en-v.md), [Contrats et achats](../fil-1-predictif/contrats-achats.md).
- **Non apprenable + exigences volatiles** : approche hybride par lots. Voir [Approches hybrides](../fil-4-pilotage/hybrides.md).
- Quel que soit le chemin : estimation, risques, puis les outils transversaux (portefeuille, EVM, OKR). Voir [Estimation](../fil-4-pilotage/estimation.md), [Risques](../fil-4-pilotage/risques.md).

# Comment lire cette carte

- La méthode principale gère **le risque dominant** : c'est elle qui tombe en premier si le domaine change de nature — une R&D matériaux qui passe en production change de ligne de la carte.
- Les compléments ne sont pas optionnels : ils traitent le risque secondaire (le DOE ne gère pas les délais, le chemin critique ne gère pas la qualité).
- Les frontières bougent avec la maturité : un produit logiciel en construction démarre en Scrum, passe en Scrumban en production, et rejoint la famille 3.
- La ligne transversale ne se négocie pas : sans portefeuille et sans mesure de la valeur acquise, chaque domaine optimise son coin sans voir le coût pour les autres.

[Retour au mode d'emploi](mode-demploi.md) · [Voir les progressions](progressions.md)
