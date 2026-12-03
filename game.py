# Jour 4 - Création du jeu en console

# On importe les bibliothèques nécessaires pour
# manipuler nos données et entraîner notre IA.

# On définit les trois caractéristiques que notre IA
# va utiliser ainsi que la valeur à prédire.


import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"

# On crée une fonction pour préparer nos données
# et entraîner notre intelligence artificielle.

def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)

    # On retire les voitures dont la puissance a été estimée.
    cars = cars[cars["horsepower_imputed"] == False].copy()

    # On convertit le poids en kilogrammes.
    cars["weight"] = (cars["weight"] * 0.453592).round()

    # On convertit la puissance en chevaux.
    cars["horsepower"] = (cars["horsepower"] * 1.01387).round()

    # On convertit la cylindrée en cm3.
    cars["displacement"] = (cars["displacement"] * 16.387064).round()

    # On convertit la consommation en L/100 km.
    cars["conso_l100km"] = (235.215 / cars["mpg"]).round(1)

    # On sélectionne les colonnes nécessaires.
    cars = cars[["car_name", "model_year", "weight",
                 "horsepower", "displacement", "conso_l100km"]]

    # On renomme nos colonnes comme au Jour 1.
    cars = cars.rename(columns={
        "car_name": "name",
        "model_year": "year",
        "displacement": "cylinders"
    })

    # On définit les caractéristiques utilisées par notre IA
    # ainsi que la valeur à prédire.
    X = cars[VARIABLES]
    y = cars[TARGET]

    # On sépare nos données en deux groupes :
    # 80 % pour l'entraînement et 20 % pour le test.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # On crée notre modèle de régression linéaire.
    modele = LinearRegression()

    # On entraîne notre IA avec les données d'entraînement.
    modele.fit(X_train, y_train)

    # On récupère les voitures de test avec leurs informations.
    test = cars.loc[X_test.index]

    # On retourne notre modèle entraîné et nos voitures de test.
    return modele, test
    
train_ai()

# On crée une fonction pour vérifier la saisie du joueur.
# On accepte les nombres positifs avec un point ou une virgule.

def read_propositions(text):
    text = text.replace(",", ".")

    try:
        proposition = float(text)

        if proposition > 0:
            return proposition

        return None

    except ValueError:
        return None

def read_propositions(text):
    text = text.replace(",", ".")

    try:
        proposition = float(text)

        if proposition > 0:
            return proposition

        return None

    except ValueError:
        return None


# 4.3 - Comparaison des propositions

# On calcule les erreurs du joueur et de notre IA
# pour déterminer le gagnant de la manche.

def compare(proposition_player, proposition_ai, real_value):

    error_player = abs(proposition_player - real_value)
    error_ai = abs(proposition_ai - real_value)

    if error_player < error_ai:
        return "player"

    elif error_ai < error_player:
        return "ai"

    else:
        return "draw"

# 4.4 - Création du jeu

def play_game(modele, test, nb_rounds=5):

    # On sélectionne 5 voitures aléatoirement.
    cars = test.sample(n=nb_rounds)

    # On initialise les scores à zéro.
    score_player = 0
    score_ai = 0

    # On crée deux listes pour stocker les erreurs.
    errors_player = []
    errors_ai = []

    # On parcourt les voitures sélectionnées une par une.
    for _, car in cars.iterrows():

        # On affiche les caractéristiques de la voiture.
        print("\n------------------------------")
        print("Voiture :", car["name"])
        print("Année :", car["year"])
        print("Poids :", car["weight"], "kg")
        print("Puissance :", car["horsepower"], "ch")
        print("Cylindrée :", car["cylinders"], "cm3")

        # On demande au joueur d'estimer la consommation.
        proposition_player = None

        # On répète la question tant que la saisie est invalide.
        while proposition_player is None:

            text = input("Votre estimation en L/100 km : ")
            proposition_player = read_propositions(text)

            if proposition_player is None:
                print("Saisie invalide. Veuillez réessayer.")

        # On calcule la prédiction de notre IA.
        caracteristiques = pd.DataFrame([car[VARIABLES]])
        proposition_ai = modele.predict(caracteristiques)[0]

        # On récupère la consommation réelle.
        real_value = car[TARGET]

        # On affiche les résultats.
        print("Votre proposition :", proposition_player)
        print("Proposition de l'IA :", round(proposition_ai, 2))
        print("Consommation réelle :", real_value)
        
        # On compare les propositions du joueur et de l'IA.
        winner = compare(proposition_player, proposition_ai, real_value)

        # On attribue un point au gagnant de la manche.
        if winner == "player":
            score_player += 1
            print("Vous gagnez la manche !")

        elif winner == "ai":
            score_ai += 1
            print("L'IA gagne la manche !")

        else:
            print("Égalité !")

        # On enregistre les erreurs de chaque manche.
        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        # On affiche le score actuel.
        print("Score : Vous", score_player, "-", score_ai, "IA")

    # On calcule les erreurs moyennes après les 5 manches.
    mean_player = sum(errors_player) / len(errors_player)
    mean_ai = sum(errors_ai) / len(errors_ai)

    # On affiche le bilan final de notre partie.
    print("\n========== PARTIE TERMINÉE ==========")

    print("Score final : Vous", score_player, "-", score_ai, "IA")

    print("Votre erreur moyenne :", round(mean_player, 2), "L/100 km")
    print("Erreur moyenne de l'IA :", round(mean_ai, 2), "L/100 km")

    # On annonce le gagnant de la partie.
    if score_player > score_ai:
        print("Félicitations, vous avez battu l'IA !")

    elif score_ai > score_player:
        print("L'IA remporte la partie !")

    else:
        print("La partie se termine sur une égalité !")


# On lance le jeu lorsque le fichier est exécuté directement.
if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)