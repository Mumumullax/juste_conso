
import pandas as pd

# 1. Demander le fichier CSV
fichier_entree = "/home/mira/Documents/lptf/projets/B1/IA/cars_raw.csv"

# 2. Lire le fichier CSV
df = pd.read_csv(fichier_entree)

print("\nFichier chargé avec succès !")
print("Dimensions :", df.shape)

# 3. Nettoyer les données manquantes
df = df.replace("?", pd.NA)

# Convertir les colonnes numériques
colonnes_numeriques = [
    "mpg",
    "cylinders",
    "displacement",
    "horsepower",
    "weight",
    "model_year"
]

for colonne in colonnes_numeriques:
    df[colonne] = pd.to_numeric(df[colonne], errors="coerce")

# Supprimer les lignes sans données nécessaires
df = df.dropna(subset=colonnes_numeriques)

# 4. Créer le nouveau tableau
nouveau_df = pd.DataFrame()

# Nom de la voiture
nouveau_df["name"] = df["car_name"]

# Année du modèle
nouveau_df["year"] = df["model_year"]

# Poids : livres vers kilogrammes
nouveau_df["weight"] = (df["weight"] * 0.45359237).round(0)

# Puissance en chevaux
nouveau_df["horsepower"] = df["horsepower"]

# Cylindrée : pouces cubes vers cm³
nouveau_df["cylinders"] = (
    df["displacement"] * 16.387064
).round(0)

# Consommation : MPG vers L/100 km
nouveau_df["conso_l100km"] = (
    235.214583 / df["mpg"]
).round(1)

# 5. Exporter le nouveau fichier CSV
fichier_sortie = "cars.csv"

nouveau_df.to_csv(
    fichier_sortie,
    index=False,
    encoding="utf-8"
)

# 6. Afficher les résultats
print("\nConversion terminée !")
print("Fichier créé :", fichier_sortie)
print("Nombre de voitures :", len(nouveau_df))

print("\nAperçu des données :")
print(nouveau_df.head())

print("\nStatistiques des données :")
print(nouveau_df.describe())
