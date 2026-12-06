# Agent des sources officielles

Demande de Timmy (6 décembre 2026) : un agent spécialisé dans les **sources officielles**, qui utilise les textes de l'**État français**, de l'**Union européenne et de la zone euro** et de l'**ONU** pour tout ce qui est officiel ou réglementaire, qui est **toujours à jour**, et qui sert pour les sources dans le contrôle des cours.

## Ce qu'il fait

1. **Il tient le registre** [`tools/official-sources.json`](../tools/official-sources.json) : les autorités et leurs domaines web, puis chaque texte cité par les cours, avec :
   - sa **citation**, écrite exactement comme dans la ligne `> **Programme officiel**` des cours ;
   - son **adresse** sur le site de l'autorité qui le publie (jamais une copie) ;
   - son **état** : `en vigueur`, `remplacé` (avec le texte qui le remplace) ou `abrogé` ;
   - ses **dates d'application** (`applies_from`, `applies_until`) ;
   - la date de sa **dernière vérification** (`verified`) et une note.
2. **Il passe sur chaque cours réécrit** (1 passe, enregistrée par `python3 tools/agent_pass.py sources <cours.md> "<constats>"`) : il confronte le programme cité et les textes officiels nommés au registre, et le registre au site officiel.
3. **Il revérifie le registre** au plus tard tous les 31 jours (`policy.max_age_days`). Le relevé du lundi le prévient une semaine avant (`policy.warn_after_days`), et annonce les textes qui cessent de s'appliquer dans l'année (`policy.horizon_days`).

## Où chercher, dans l'ordre

| Autorité | Textes | Sites |
|---|---|---|
| État français | lois, décrets, arrêtés (version consolidée, en vigueur à une date) | [Légifrance](https://www.legifrance.gouv.fr/), [Journal officiel](https://www.journal-officiel.gouv.fr/) |
| État français | programmes scolaires et universitaires | [BO de l'Éducation nationale](https://www.education.gouv.fr/bulletin-officiel), [BO de l'Enseignement supérieur](https://www.enseignementsup-recherche.gouv.fr/fr/bulletin-officiel), [Éduscol](https://eduscol.education.gouv.fr/) |
| État français | certifications professionnelles | [France compétences, RNCP](https://www.francecompetences.fr/recherche_certificationprofessionnelle/) |
| Union européenne, zone euro | règlements, directives, décisions ; textes de la Banque centrale européenne | [EUR-Lex](https://eur-lex.europa.eu/), [BCE, l'euro](https://www.ecb.europa.eu/euro/) |
| ONU et institutions | traités, conventions, recommandations | [Collection des traités](https://treaties.un.org/), [ONU](https://www.un.org/fr/), [Unesco](https://www.unesco.org/fr), [OIT](https://www.ilo.org/fr) |

Un résumé (site de cours, syndicat, éditeur, encyclopédie) peut aider à trouver un texte, jamais à le citer.

## Comment vérifier un texte

1. Ouvrir le texte sur le site de l'autorité ; pour une loi ou un arrêté, prendre la **version en vigueur** à la date du jour sur Légifrance.
2. Lire l'article d'**application** (« entrent en application à la rentrée… ») et l'article qui **remplace** ou **abroge** un texte plus ancien.
3. Chercher un texte plus récent sur le même objet (BO récents, Légifrance « texte modifié par »).
4. Mettre le registre à jour : état, dates, remplaçant, `verified` à la date du jour, note qui dit ce qui a été lu.
5. Lancer `python3 tools/check_format.py .` : un cours qui cite un texte remplacé ou pas encore applicable apparaît en erreur `source-officielle` ; on corrige sa ligne de programme, puis on refait les passes demandées.

## Ce que contrôle le vérificateur

| Code | Règle |
|---|---|
| `source-officielle` | le programme cité est un texte du registre qui s'applique aujourd'hui |
| `source-lien` | un lien qui nomme un texte officiel pointe vers un domaine officiel du registre |
| `source-registre` | le registre est cohérent et revérifié depuis moins de 31 jours |
| `agents` | chaque cours réécrit a sa passe de l'agent des sources, faite sur le texte actuel |

Le relevé hebdomadaire est `python3 tools/check_sources.py` : il écrit `verif-sources.md`, que le contrôle du lundi publie dans le ticket GitHub « Sources officielles à revérifier ».

## Code

Conception par le domaine (DDD), dans [`tools/official_sources/`](../tools/official_sources/) :

- `domain.py` : `Authority`, `OfficialText`, `Policy` et l'agrégat `SourceRegistry` avec ses invariants ;
- `citations.py` et `review.py` : services d'application (contrôle d'un cours, relevé hebdomadaire) ;
- `repository.py` : lecture du registre JSON.

Les tests sont dans `tests/test_official_sources.py` (domaine, contrôle, vrai registre) et dans la classe `TestOfficialSources` de `tests/test_check_format.py` (vérificateur).
