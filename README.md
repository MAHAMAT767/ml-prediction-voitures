# 🚗 Prédiction du Prix des Voitures Usagées

Projet de Machine Learning déployé avec **FastAPI** et **Streamlit**.

L'objectif : prédire automatiquement le prix d'une voiture usagée à partir de ses caractéristiques.

---

## 📁 Structure du projet

```
├── train_model.py       # Entraînement du modèle et sauvegarde en PKL
├── main.py              # API REST avec FastAPI
├── app.py               # Interface utilisateur avec Streamlit
├── voitures_usagees.xlsx  # Dataset (50 voitures)
├── requirements.txt     # Dépendances Python
└── README.md
```

---

## ⚙️ Comment fonctionne le projet

```
train_model.py  →  génère  →  model.pkl
                                  ↓
                            main.py (FastAPI)
                                  ↑
                            app.py (Streamlit)
```

1. `train_model.py` prépare les données, entraîne un modèle de **Régression Linéaire** et le sauvegarde dans `model.pkl`
2. `main.py` charge ce modèle et expose un endpoint `/predict` via une API REST
3. `app.py` affiche un formulaire dans le navigateur et envoie les données à l'API

---

## 🚀 Installation et lancement

### 1. Cloner le dépôt
```bash
git clone https://github.com/TON_USERNAME/NOM_DU_REPO.git
cd NOM_DU_REPO
```

### 2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3. Générer le modèle
```bash
python train_model.py
```
> Cela crée le fichier `model.pkl` dans le dossier.

### 4. Lancer l'API (Terminal 1)
```bash
uvicorn main:app --port 8000
```
> L'API est disponible sur : http://127.0.0.1:8000
> Documentation interactive : http://127.0.0.1:8000/docs

### 5. Lancer l'interface (Terminal 2)
```bash
streamlit run app.py
```
> L'interface s'ouvre sur : http://localhost:8501

---

## 📊 Dataset

Le fichier `voitures_usagees.xlsx` contient 50 lignes (50 voitures) et 6 colonnes (variables) :

| Colonne | Description |
|---------|-------------|
| Prix | Prix de vente (variable cible) |
| AnneeFab | Année de fabrication |
| AnneeAch | Année d'achat |
| Km | Kilométrage |
| Trans | Transmission (automatique / manuelle) |
| Couleur | Couleur du véhicule |

---

## 🧠 Modèle

- **Algorithme** : Régression Linéaire
- **Features** : Km, Age, Transmission, Couleur
- **Performance** : R² = 0.85
- **Prétraitement** : StandardScaler, encodage des variables catégorielles

---

## 🛠️ Technologies

| Outil | Rôle |
|-------|------|
| scikit-learn | Entraînement du modèle |
| pickle | Sauvegarde du modèle (.pkl) |
| FastAPI | API REST |
| Streamlit | Interface utilisateur |
| pandas | Manipulation des données |

---

## 👨‍💻 Auteur

MAHAMAT HAROUN IBRAHIM
Étudiant en Master 2 Informatique de Gestion — UCAO Sénégal
