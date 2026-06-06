import re


def nettoyer_texte(texte):
    texte = texte.lower()
    texte = re.sub(r"[^\w\sàâäéèêëîïôöùûüç]", "", texte)
    return texte


def analyser_sentiment(avis):

    texte = nettoyer_texte(avis)

    mots_positifs = [
        "excellent",
        "parfait",
        "rapide",
        "rapidement",
        "efficace",
        "satisfait",
        "agréable",
        "résolu",
        "recommande",
        "génial",
        "super",
        "conforme",
        "fonctionne bien",
        "merci"
    ]

    mots_negatifs = [
        "mauvais",
        "cassé",
        "déçu",
        "retard",
        "panne",
        "bug",
        "impossible",
        "erreur",
        "lent",
        "nul",
        "catastrophique",
        "remboursement",
        "réclamation"
    ]

    score_positif = 0
    score_negatif = 0

    for mot in mots_positifs:
        if mot in texte:
            score_positif += 1

    for mot in mots_negatifs:
        if mot in texte:
            score_negatif += 1

    # Cas spéciaux positifs
    if "pas mal" in texte:
        score_positif += 2

    if "résolu mon problème" in texte:
        score_positif += 2

    if "aucun problème" in texte:
        score_positif += 2

    if "sans problème" in texte:
        score_positif += 2

    # Cas de sarcasme simple
    if "super encore" in texte:
        score_negatif += 3

    if "formidable encore" in texte:
        score_negatif += 3

    if score_positif > score_negatif:
        sentiment = "positif"
    elif score_negatif > score_positif:
        sentiment = "négatif"
    elif score_positif == 0 and score_negatif == 0:
        sentiment = "neutre"
    else:
        sentiment = "mitigé"

    return sentiment


def detecter_categorie(avis):

    texte = nettoyer_texte(avis)

    categories = {
        "livraison": [
            "livraison",
            "colis",
            "transport",
            "commande"
        ],
        "paiement": [
            "paiement",
            "facture",
            "remboursement"
        ],
        "application": [
            "application",
            "appli",
            "bug",
            "panne"
        ],
        "support client": [
            "service client",
            "support",
            "conseiller",
            "équipe",
            "problème"
        ],
        "administratif": [
            "demande",
            "dossier",
            "administratif"
        ]
    }

    for categorie, mots in categories.items():
        for mot in mots:
            if mot in texte:
                return categorie

    return "general"


def niveau_confiance(sentiment):

    if sentiment in ["positif", "négatif"]:
        return "élevée"

    if sentiment == "mitigé":
        return "moyenne"

    return "faible"