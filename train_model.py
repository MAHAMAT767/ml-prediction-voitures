import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import pickle

# --- Charger les données ---
df = pd.read_excel('voitures_usagees.xlsx')

# --- Nettoyer les données ---
df['Couleur'] = df['Couleur'].fillna('autre')  # remplacer les cases vides

# --- Créer de nouvelles colonnes ---
df['Age'] = df['AnneeAch'] - df['AnneeFab']
df['Trans_enc'] = (df['Trans'] == 'automatique').astype(int)  # automatique=1, manuelle=0
df['Couleur_noire'] = (df['Couleur'] == 'noire').astype(int)
df['Couleur_rouge'] = (df['Couleur'] == 'rouge').astype(int)

# --- Choisir les colonnes du modèle ---
X = df[['Km', 'Age', 'Trans_enc', 'Couleur_noire', 'Couleur_rouge']]
y = df['Prix']

# --- Standardiser les données ---
scaler = StandardScaler()
X = scaler.fit_transform(X)

# --- Diviser en train et test ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# --- Entraîner le modèle ---
model = LinearRegression()
model.fit(X_train, y_train)

# --- Sauvegarder le modèle dans un fichier PKL ---
fichier = open('model.pkl', 'wb')
pickle.dump({'model': model, 'scaler': scaler}, fichier)
fichier.close()

print("Modèle sauvegardé !")
