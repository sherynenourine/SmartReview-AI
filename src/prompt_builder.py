def construire_prompt(avis):

    prompt = f"""
Tu es un expert en analyse d'avis clients.

Analyse l'avis suivant :

"{avis}"

Retourne un JSON contenant :

- sentiment
- confiance
- categorie
- justification
- points_positifs
- points_negatifs
- action_recommandee
"""

    return prompt