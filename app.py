from pathlib import Path
from datetime import datetime

import pandas as pd
import streamlit as st

from src.ai_client import analyze_with_simulated_ai

HISTORY_PATH = Path("data/resultats_analyses.csv")
TEST_DATA_PATH = Path("data/avis_test.csv")


st.set_page_config(
    page_title="SmartReview AI",
    page_icon="🤖",
    layout="wide"
)


def save_analysis(review_text: str, result: dict, human_validation: str = ""):
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)

    row = {
        "date_analyse": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "avis": review_text,
        "sentiment": result["sentiment"],
        "confiance": result["confiance"],
        "categorie": result["categorie"],
        "justification": result["justification"],
        "points_positifs": " | ".join(result["points_positifs"]),
        "points_negatifs": " | ".join(result["points_negatifs"]),
        "action_recommandee": result["action_recommandee"],
        "validation_humaine": human_validation
    }

    new_df = pd.DataFrame([row])

    if HISTORY_PATH.exists():
        old_df = pd.read_csv(HISTORY_PATH)
        final_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        final_df = new_df

    final_df.to_csv(HISTORY_PATH, index=False, encoding="utf-8")


def detect_priority(result: dict) -> str:
    if result["sentiment"] == "négatif" and result["categorie"] in [
        "paiement",
        "remboursement",
        "application",
        "livraison"
    ]:
        return "Priorité élevée"

    if result["sentiment"] == "mitigé":
        return "Priorité moyenne"

    return "Priorité faible"


def display_result(result: dict):
    priority = detect_priority(result)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Sentiment", result["sentiment"])

    with col2:
        st.metric("Confiance", result["confiance"])

    with col3:
        st.metric("Catégorie", result["categorie"])

    if priority == "Priorité élevée":
        st.error(f"🚨 {priority}")
    elif priority == "Priorité moyenne":
        st.warning(f"⚠️ {priority}")
    else:
        st.success(f"✅ {priority}")

    st.subheader("Justification")
    st.write(result["justification"])

    st.subheader("Points positifs")
    if result["points_positifs"]:
        for point in result["points_positifs"]:
            st.write(f"✅ {point}")
    else:
        st.write("Aucun point positif détecté.")

    st.subheader("Points négatifs")
    if result["points_negatifs"]:
        for point in result["points_negatifs"]:
            st.write(f"❌ {point}")
    else:
        st.write("Aucun point négatif détecté.")

    st.subheader("Action recommandée")
    st.info(result["action_recommandee"])


st.title("🤖 SmartReview AI")
st.write("Application simple d’analyse d’avis clients avec IA générative simulée et prompt engineering.")

tab_analyse, tab_tests, tab_historique, tab_stats = st.tabs(
    [
        "Analyse d’un avis",
        "Tests automatiques",
        "Historique",
        "Visualisation"
    ]
)

with tab_analyse:
    st.header("Analyse d’un avis client")

    review_text = st.text_area(
        "Saisissez un avis client :",
        height=160,
        placeholder="Exemple : Le produit est bon mais la livraison a été beaucoup trop longue."
    )

    human_validation = st.selectbox(
        "Validation humaine optionnelle :",
        ["", "correct", "à vérifier", "incorrect"]
    )

    if st.button("Analyser l’avis"):
        if not review_text.strip():
            st.warning("Veuillez saisir un avis avant de lancer l’analyse.")
        else:
            result = analyze_with_simulated_ai(review_text)

            st.subheader("Résultat de l’analyse")
            display_result(result)

            save_analysis(review_text, result, human_validation)

            st.success("Analyse enregistrée dans data/resultats_analyses.csv")

with tab_tests:
    st.header("Tests automatiques sur les avis de référence")

    if TEST_DATA_PATH.exists():
        test_df = pd.read_csv(TEST_DATA_PATH)

        results = []

        for _, row in test_df.iterrows():
            result = analyze_with_simulated_ai(row["avis"])

            correct = result["sentiment"] == row["label_attendu"]

            results.append({
                "id": row["id"],
                "avis": row["avis"],
                "label_attendu": row["label_attendu"],
                "sentiment_obtenu": result["sentiment"],
                "categorie_attendue": row["categorie_attendue"],
                "categorie_obtenue": result["categorie"],
                "correct": "Oui" if correct else "Non",
                "difficulte": row["difficulte"]
            })

        results_df = pd.DataFrame(results)

        st.dataframe(results_df, use_container_width=True)

        accuracy = (results_df["correct"] == "Oui").mean() * 100
        st.metric("Taux de réussite sur les tests", f"{accuracy:.1f} %")

        csv = results_df.to_csv(index=False, encoding="utf-8")
        st.download_button(
            label="Télécharger les résultats des tests",
            data=csv,
            file_name="resultats_tests_smartreview.csv",
            mime="text/csv"
        )

    else:
        st.warning("Le fichier data/avis_test.csv est introuvable.")

with tab_historique:
    st.header("Historique des analyses")

    if HISTORY_PATH.exists():
        history_df = pd.read_csv(HISTORY_PATH)

        st.dataframe(history_df, use_container_width=True)

        csv = history_df.to_csv(index=False, encoding="utf-8")

        st.download_button(
            label="Télécharger l’historique CSV",
            data=csv,
            file_name="resultats_analyses.csv",
            mime="text/csv"
        )
    else:
        st.info("Aucune analyse enregistrée pour le moment.")

with tab_stats:
    st.header("Visualisation des sentiments")

    if HISTORY_PATH.exists():
        history_df = pd.read_csv(HISTORY_PATH)

        if not history_df.empty:
            st.subheader("Répartition des sentiments")
            sentiment_counts = history_df["sentiment"].value_counts()
            st.bar_chart(sentiment_counts)

            st.subheader("Répartition des catégories")
            category_counts = history_df["categorie"].value_counts()
            st.bar_chart(category_counts)

            st.subheader("Répartition des niveaux de confiance")
            confidence_counts = history_df["confiance"].value_counts()
            st.bar_chart(confidence_counts)
        else:
            st.info("L’historique est vide.")
    else:
        st.info("Aucune donnée disponible pour les visualisations.")