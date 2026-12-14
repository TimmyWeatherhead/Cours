"""Quality of the sources that the courses and the agents use (rule of Timmy, 2026-12-07).

« Cette démonstration doit être issue de sources officielles dans leur domaine.
Si tu n'en trouves pas, recherche suivant des critères qui gardent la qualité
universitaire de l'information (à appliquer sur tous les agents). »

Layers (domain-driven design, rule of Timmy):
- domain.py: SourceTier, the SourcePolicy aggregate that sorts a web address
  into a tier, the review of the sources of a demonstration, and the
  SourceDirectory of trusted sites by field (DirectorySection, DirectorySite);
- repository.py: infrastructure (tools/source-quality.json, and the official
  authorities of tools/official-sources.json for the official tier).
check_format.py (code « source-demonstration ») and the agent files
(ai_agents.definitions) use this package.
"""
