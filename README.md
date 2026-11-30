# La Juste Conso contre l'IA

Projet IA – B1 · La Plateforme

## Le projet

Une voiture s'affiche avec son poids, sa puissance et sa cylindrée. Le joueur doit deviner combien elle consomme aux 100 km. Une IA fait aussi sa proposition, puis la vraie valeur est révélée : le plus proche marque le point.

L'IA de ce jeu, je l'ai construite moi-même, étape par étape. Dans ce projet, une IA est une formule dont les nombres ont été trouvés à partir d'exemples. Ici, les exemples sont 392 vraies voitures, et la formule estime la consommation à partir du poids, de la puissance et de la cylindrée.

## Les données

Le fichier `cars.csv` contient 392 voitures vendues entre 1970 et 1982. Il est tiré du jeu de données [Auto MPG](https://archive.ics.uci.edu/dataset/9/auto+mpg) (UCI Machine Learning Repository, licence CC BY 4.0), converti en unités françaises.

| Colonne        | Contenu                                      |
| -------------- | -------------------------------------------- |
| `name`         | Modèle de la voiture                         |
| `year`         | Année du modèle                              |
| `weight`       | Poids (kg)                                   |
| `horsepower`   | Puissance (ch)                               |
| `cylinders`    | Cylindrée (cm³)                              |
| `conso_l100km` | Consommation (L/100 km), la valeur à prédire |

## Les étapes du projet

1. **Explorer les données** : lire le tableau avec pandas, trouver les voitures les plus économes et les plus gourmandes, tracer la consommation en fonction du poids, de la puissance et de la cylindrée.
2. **Construire une première IA à la main** : une droite `consommation = a × poids + b`, sans bibliothèque d'IA. J'ai cherché moi-même les meilleures valeurs de `a` et `b`, puis j'ai fait chercher l'ordinateur sur une grille de valeurs.
3. **Utiliser une bibliothèque** : entraîner le modèle avec scikit-learn, le tester sur des voitures qu'il n'a jamais vues, et le comparer à une « IA » qui donnerait toujours la consommation moyenne.
4. **Le jeu** : assembler le tout dans un programme en console, `game.py`.

## Contenu du dépôt

| Fichier            | Rôle                                                                 |
| ------------------ | -------------------------------------------------------------------- |
| `cars_data.ipynb`  | Notebook des trois premières étapes, avec mes réponses aux questions |
| `game.py`          | Le jeu en console                                                    |
| `cars.csv`         | Les données                                                          |
| `requirements.txt` | Les bibliothèques à installer                                        |

## Lancer le jeu

...en cour de création...

Le jeu tire 5 voitures au hasard. Pour chacune, tapez votre estimation en L/100 km (la virgule est acceptée). À la fin, le programme affiche votre erreur moyenne et celle de l'IA.

## Outils

Python 3, pandas, matplotlib, scikit-learn, Jupyter dans VS Code.

## Limites

Les voitures du jeu de données ont plus de quarante ans : l'IA ne sait rien dire des voitures d'aujourd'hui. Elle ne regarde aussi que trois caractéristiques, alors que la consommation dépend d'autres choses (aérodynamisme, type de moteur, conduite…).
