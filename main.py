from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# --- Charger le modèle sauvegardé ---
fichier = open('model.pkl', 'rb')
bundle = pickle.load(fichier)
fichier.close()

model  = bundle['model']
scaler = bundle['scaler']

# --- Créer l'application FastAPI ---
app = FastAPI()

# --- Définir les données qu'on va recevoir ---
class Voiture(BaseModel):
    km: int
    annee_fab: int
    annee_ach: int
    transmission: str   # "automatique" ou "manuelle"
    couleur: str        # "rouge", "noire" ou "autre"

# --- Route d'accueil ---
@app.get("/")
def accueil():
    return {"message": "API fonctionne !"}

# --- Route de prédiction ---
@app.post("/predict")
def predict(voiture: Voiture):

    # Recalculer les mêmes colonnes qu'au moment de l'entraînement
    age           = voiture.annee_ach - voiture.annee_fab
    trans_enc     = 1 if voiture.transmission == "automatique" else 0
    couleur_noire = 1 if voiture.couleur == "noire" else 0
    couleur_rouge = 1 if voiture.couleur == "rouge" else 0

    # Mettre les valeurs dans un tableau
    X = np.array([[voiture.km, age, trans_enc, couleur_noire, couleur_rouge]])

    # Standardiser + prédire
    X = scaler.transform(X)
    prix = model.predict(X)[0]

    return {"prix_predit": round(float(prix), 2)}
