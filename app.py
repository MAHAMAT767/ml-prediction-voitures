import streamlit as st
import requests

# --- Titre de la page ---
st.title("Prédiction du prix d'une voiture")

# --- Les champs à remplir ---
km           = st.number_input("Kilométrage", value=80000)
annee_fab    = st.number_input("Année de fabrication", value=2015)
annee_ach    = st.number_input("Année d'achat", value=2017)
transmission = st.selectbox("Transmission", ["automatique", "manuelle"])
couleur      = st.selectbox("Couleur", ["rouge", "noire", "autre"])

# --- Bouton pour lancer la prédiction ---
if st.button("Prédire le prix"):

    # Préparer les données à envoyer à l'API
    donnees = {
        "km": km,
        "annee_fab": annee_fab,
        "annee_ach": annee_ach,
        "transmission": transmission,
        "couleur": couleur
    }

    # Envoyer les données à FastAPI
    reponse = requests.post("http://127.0.0.1:8000/predict", json=donnees)

    # Afficher le résultat
    resultat = reponse.json()
    st.success(f"Prix estimé : {resultat['prix_predit']} FCFA")
