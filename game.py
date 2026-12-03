import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


# entraîner l'IA (reprise du code de mercred avec 3 variables)
def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)
    X = cars[VARIABLES]
    y = cars[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    # On récupère les lignes complètes (avec name, year...) des voitures de test
    test = cars.loc[X_test.index]
    return modele, test


# Lire la saisi du joueur
def read_propositions(text):
    text = text.strip().replace(",", ".")   # accepte la virgule française
    try:
        value = float(text)
    except ValueError:
        return None                          # pas un nombre
    if value <= 0:
        return None                          # doit être strictement positif
    return value


# Qui est le plus proche de la vraie valeur..?
def compare(proposition_player, proposition_ai, real_value):
    error_player = abs(proposition_player - real_value)
    error_ai = abs(proposition_ai - real_value)
    if error_player < error_ai:
        return "player"
    elif error_ai < error_player:
        return "ai"
    else:
        return "draw"


# La partie complète (seule fonction qui fait print / input)
def play_game(modele, test, nb_rounds=5):
    # Tirer les voitures et préparer les score
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    # parcourir les cars
    round_number = 1
    for _, car in cars.iterrows():
        # Afficher la voiture et demander une estimation valide
        print()
        print(f"Manche {round_number} : {car['name']} ({car['year']}) - "
              f"{car['weight']} kg, {car['horsepower']} ch, {car['cylinders']} cm3")

        proposition_player = None
        while proposition_player is None:
            text = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(text)
            if proposition_player is None:
                print("Saisie invalide : entrez un nombre strictement positif.")

        # Prédic. de l'IA (une ligne, les 3 variables dans l'ordre)
        car_data = pd.DataFrame([car[VARIABLES]]).astype(float)
        proposition_ai = modele.predict(car_data)[0]

        # Comparer, mettre à jour les resultats, scores er erreurs
        real_value = car[TARGET]
        winner = compare(proposition_player, proposition_ai, real_value)
        if winner == "player":
            score_player += 1
            winner_text = "vous"
        elif winner == "ai":
            score_ai += 1
            winner_text = "ia"
        else:
            winner_text = "égalité"

        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        print(f"Vraie conso : {real_value:.1f} | Vous : {proposition_player:.1f} "
              f"| IA : {proposition_ai:.1f} -> gagnant : {winner_text}")
        print(f"Score : vous {score_player} - {score_ai} IA")

        round_number += 1

    # Bilan de partie
    print()
    print("Partie terminée !")
    print(f"Votre erreur moyenne : {sum(errors_player) / len(errors_player):.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {sum(errors_ai) / len(errors_ai):.2f} L/100 km")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
