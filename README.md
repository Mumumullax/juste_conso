# La Juste Conso contre l'IA

## Présentation du projet

Dans le cadre de notre formation à La Plateforme,
nous avons réalisé un projet permettant de découvrir
le fonctionnement de l'intelligence artificielle.

Notre objectif est de créer une IA capable de prédire
la consommation d'une voiture à partir de son poids,
de sa puissance et de sa cylindrée.

Nous avons ensuite développé un jeu en Python dans lequel
le joueur affronte notre IA sur cinq manches.
Celui qui se rapproche le plus de la consommation réelle
remporte le point.

## Technologies utilisées

- Python : pour développer notre programme et notre jeu.
- Pandas : pour lire, nettoyer et manipuler nos données.
- Matplotlib : pour représenter nos données sous forme de graphiques.
- Scikit-learn : pour entraîner notre intelligence artificielle.
- Jupyter Notebook : pour réaliser nos analyses et nos expérimentations.
- Git et GitHub : pour sauvegarder et partager notre travail.
- VS Code : pour écrire et exécuter notre code.

## Installation et lancement du jeu

### Prérequis

- Python 3
- Les bibliothèques nécessaires au projet

### Installation des bibliothèques

On installe les bibliothèques nécessaires avec la commande suivante :

```bash
pip install pandas matplotlib scikit-learn
```

### Lancement du jeu

On vérifie que les fichiers `game.py` et `cars.csv`
se trouvent dans le même dossier.

On lance ensuite notre jeu depuis le terminal :

```bash
python game.py
```

## Règles du jeu

- Notre programme sélectionne 5 voitures aléatoirement.
- On affiche le nom, l'année, le poids, la puissance
  et la cylindrée de chaque voiture.
- Le joueur propose une estimation de la consommation.
- Notre IA calcule sa propre estimation.
- Celui qui se rapproche le plus de la consommation réelle
  remporte un point.
- En cas d'égalité, aucun point n'est attribué.
- À la fin des 5 manches, on affiche le score final,
  les erreurs moyennes et le gagnant de la partie.

  ## Déroulement du projet

### Jour 1 - Exploration des données

Nous avons nettoyé et analysé un ensemble de données
contenant 392 voitures. Nous avons réalisé des graphiques
pour comprendre la relation entre les caractéristiques
des voitures et leur consommation.

### Jour 2 - Création de notre première IA à la main

Nous avons découvert la régression linéaire en recherchant
les meilleurs paramètres pour réduire les erreurs de
prédiction, sans utiliser de bibliothèque d'intelligence
artificielle.

### Jour 3 - Entraînement avec Scikit-learn

Nous avons séparé nos données en deux groupes :
313 voitures pour l'entraînement et 79 pour le test.
Nous avons entraîné notre modèle avec trois variables :
le poids, la puissance et la cylindrée.
Notre IA obtient une erreur moyenne d'environ 1,21 L/100 km
sur les 79 voitures de test.

### Jour 4 - Création du jeu en console

Nous avons réutilisé les connaissances acquises durant
les trois premiers jours pour développer un jeu permettant
au joueur d'affronter notre intelligence artificielle.
Nous avons également mis en place un système de points,
une vérification des saisies et un bilan de fin de partie.

## Ce que nous avons compris de l'intelligence artificielle

- Une IA apprend à partir de données et d'exemples.
- Apprendre consiste à trouver les paramètres qui réduisent les erreurs.
- On sépare les données d'entraînement et de test pour vérifier sa fiabilité.
- Une IA peut faire des prédictions sans connaître la réponse à l'avance.
- Une IA n'est pas parfaite et ses résultats dépendent des données utilisées.

## Les limites de notre IA

Notre intelligence artificielle a été entraînée sur des
voitures commercialisées entre 1970 et 1982.

Elle n'est donc pas adaptée aux voitures modernes,
notamment aux véhicules hybrides et électriques.

De plus, notre modèle utilise seulement trois caractéristiques.
D'autres facteurs peuvent influencer la consommation,
comme le type de moteur, l'aérodynamisme ou les conditions
de conduite.

## Source des données

Les données utilisées dans ce projet proviennent du jeu
de données Auto MPG de l'UCI Machine Learning Repository.

https://archive.ics.uci.edu/dataset/9/auto+mpg

Licence : CC BY 4.0