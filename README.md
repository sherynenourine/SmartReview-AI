# SmartReview AI

### Présentation

SmartReview AI est une application simple d’analyse d’avis clients avec IA générative et prompt engineering.

### Objectif

L’objectif est de permettre à un utilisateur de saisir un avis client et d’obtenir une analyse structurée comprenant :

- le sentiment ;
- le niveau de confiance ;
- une justification ;
- les points positifs ;
- les points négatifs ;
- la catégorie ;
- une action recommandée.

### Structure

- `data/` : données de test et résultats d’analyse
- `prompts/` : prompt principal utilisé pour l’analyse
- `src/` : fonctions Python de traitement et de simulation IA
- `reports/` : rapport final du projet
- `captures/` : captures éventuelles
- `notebooks/` : notebooks optionnels
- `models/` : modèles éventuels sauvegardés

### Lancement

Installer les dépendances :

```bash
pip install -r requirements.txt

## Architecture

app.py
src/ai_client.py
prompts/prompt_analyse_sentiment.md
data/avis_test.csv
reports/rapport_final.md

## Exemple de résultat JSON

{
  "sentiment": "positif",
  "confiance": "élevée",
  "categorie": "livraison",
  "justification": "...",
  "points_positifs": [],
  "points_negatifs": [],
  "action_recommandee": "..."
}
