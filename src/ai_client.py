from src.analysis_utils import (
    analyser_sentiment,
    detecter_categorie,
    niveau_confiance
)


def analyze_with_simulated_ai(avis: str) -> dict:
    sentiment = analyser_sentiment(avis)
    categorie = detecter_categorie(avis)
    confiance = niveau_confiance(sentiment)

    points_positifs = []
    points_negatifs = []

    if sentiment == "positif":
        points_positifs.append("élément positif détecté dans l'avis")
    elif sentiment == "négatif":
        points_negatifs.append("élément négatif détecté dans l'avis")
    elif sentiment == "mitigé":
        points_positifs.append("élément positif détecté dans l'avis")
        points_negatifs.append("élément négatif détecté dans l'avis")

    if sentiment == "positif":
        action = "Valoriser ce retour client et maintenir la qualité du service."
    elif sentiment == "négatif":
        action = "Contacter rapidement le client pour comprendre et résoudre le problème."
    elif sentiment == "mitigé":
        action = "Analyser les points positifs et négatifs afin d'améliorer l'expérience client."
    else:
        action = "Aucune action urgente n'est nécessaire."

    return {
        "sentiment": sentiment,
        "confiance": confiance,
        "categorie": categorie,
        "justification": "Analyse simulée à partir de mots clés et de règles simples.",
        "points_positifs": points_positifs,
        "points_negatifs": points_negatifs,
        "action_recommandee": action
    }