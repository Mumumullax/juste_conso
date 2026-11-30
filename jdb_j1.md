# Journal de bord – Projet IA « La Juste Conso »

**Jour 1 – Lundi 30 novembre 2026**

## Une semaine pour construire une IA

La filière IA n'est pas celle qui m'attire le plus. Mais en tant qu'apprenante en informatique, je ne peux pas passer à côté : l'IA fait partie de notre génération, et nous serons amenés à travailler avec elle, et sur elle. Ce projet est l'occasion de comprendre ce qu'il y a vraiment derrière ce mot.

### Ce que je retiens du kick-off

Une IA, c'est une **formule avec des réglages** :

**variables → formule → prédiction**

Pour trouver les bons réglages, on suit une boucle : **essayer** des valeurs, **mesurer** l'erreur, **ajuster**, puis recommencer.

> **Pour aller plus loin :** les « réglages » s'appellent les **paramètres** du modèle. « Apprendre », pour une IA, veut simplement dire trouver les paramètres qui donnent la plus petite erreur sur des exemples connus.

### Le programme de la semaine

| Jour     | Ce qu'on fait                      | Où        | Ce qu'on découvre                               |
| -------- | ---------------------------------- | --------- | ----------------------------------------------- |
| Lundi    | Explorer les données               | notebook  | Lire un tableau de données, tracer un graphique |
| Mardi    | Notre première IA, à la main       | notebook  | Ce que veut dire « apprendre »                  |
| Mercredi | Laisser une bibliothèque apprendre | notebook  | Entraîner et évaluer une IA                     |
| Jeudi    | Le jeu en console                  | `game.py` | Assembler les morceaux dans un vrai programme   |
| Vendredi | Soutenance                         | –         | Démo et explications                            |

Avant de commencer, je prépare mon repo Git pour le projet.

---

## Installation de l'environnement

- J'ai lancé `pip install pandas matplotlib scikit-learn` et j'ai obtenu l'erreur `externally-managed-environment` : Ubuntu bloque l'installation de paquets Python directement dans le système.
- J'ai installé l'outil des environnements virtuels avec `sudo apt install python3-venv python3-full`.
- J'ai créé le dossier du projet avec `mkdir -p ~/juste_conso && cd ~/juste_conso`.
- J'ai créé un environnement virtuel avec `python3 -m venv .venv`.
- Je l'ai activé avec `source .venv/bin/activate`.
- J'ai installé les bibliothèques avec `pip install pandas matplotlib scikit-learn jupyter ipykernel`.
- J'ai vérifié l'installation avec `python -c "import pandas, matplotlib, sklearn"` : aucune erreur, tout est en place.
- J'ai appris à sortir de l'environnement avec `deactivate`.

> **Pour aller plus loin :**
>
> - **Pourquoi Ubuntu bloque `pip` ?** Le système utilise lui-même Python pour fonctionner. Installer des paquets par-dessus pourrait casser des outils d'Ubuntu. Le message `externally-managed-environment` est une protection, pas un bug.
> - **Un environnement virtuel (`.venv`)**, c'est un dossier qui contient une copie de Python et ses propres bibliothèques, isolées du reste de l'ordinateur. Chaque projet a son environnement : les versions installées pour un projet ne gênent pas les autres.
> - **`source .venv/bin/activate`** dit au terminal d'utiliser le Python du `.venv` plutôt que celui du système. Le préfixe `(.venv)` apparaît alors devant l'invite de commande.

---

## Récupérer les données

Le fichier attendu par le sujet n'avait pas le bon nom. J'ai donc téléchargé le dossier zip **Auto MPG** depuis le lien du sujet : c'est le jeu de données original de l'**UCI Machine Learning Repository**, une base de données publique très utilisée pour apprendre le machine learning.

Le zip contient plusieurs fichiers. Mon travail : transformer les données brutes en un fichier CSV propre.

J'ouvre le premier fichier :

![[Capture d’écran du 2026-11-30 13-11-53.png]]

Ce que j'observe :

- le fichier est au format `.data`, pas `.csv` ;
- il n'y a **pas de ligne d'en-tête** : les colonnes n'ont pas de nom ;
- les valeurs sont séparées par des **espaces**, pas par des virgules.

![[Capture d’écran du 2026-11-30 13-37-58.png]]

![[Capture d’écran du 2026-11-30 13-38-03.png]]

> **Pour aller plus loin :** le fichier `auto-mpg.names` du zip décrit les 9 colonnes (mpg, cylinders, displacement, horsepower, weight, acceleration, model year, origin, car name). Il indique aussi que certaines puissances sont manquantes et notées `?`. C'est pour ça qu'en lisant le fichier, j'ai ajouté `na_values="?"` puis `dropna()` : je suis passée de **398 à 392 voitures**.

### Installer et lancer Jupyter

Jupyter n'était pas encore installé dans mon environnement :

```bash
cd ~/juste_conso
source .venv/bin/activate
pip install jupyter
```

- J'ai lancé Jupyter avec `jupyter notebook` : il s'ouvre dans le navigateur, à l'adresse `localhost:8888`.
- J'ai ajouté `auto-mpg.data` dans le dossier du projet avec le bouton **Upload**.
- J'ai créé un notebook (**New → Notebook**) et je l'ai testé avec `print("bonjour")`.

![[Capture d’écran du 2026-11-30 13-46-28.png]]

> **Pour aller plus loin :** `localhost` veut dire « mon propre ordinateur ». Jupyter fait tourner un petit serveur en local, et le navigateur sert seulement d'interface. C'est pour ça que fermer le terminal arrête Jupyter.

### Mes premières lignes de code, expliquées

**`import pandas as pd`**
Python seul ne sait pas lire de tableaux de données. pandas est une **bibliothèque** : un ensemble d'outils déjà écrits, que j'ai installé avec `pip`. `import pandas` veut dire « charge cet outil ». `as pd` lui donne un surnom plus court : on écrit ensuite `pd` au lieu de `pandas`.

**`pd.read_csv("auto-mpg.data")`**
`read_csv` est une fonction de pandas qui lit un fichier CSV : un fichier texte où chaque ligne est un élément (ici une voiture) et où les valeurs sont séparées par un caractère. On lui donne le nom du fichier entre guillemets. Le fichier doit se trouver dans le même dossier que le notebook.

Comme mon fichier n'est pas un vrai CSV, j'ai dû préciser à pandas comment le lire :

```python
colonnes = ["mpg", "nb_cylinders", "displacement", "horsepower", "weight",
            "acceleration", "model_year", "origin", "name"]

d = pd.read_csv("auto-mpg.data", sep=r"\s+", names=colonnes, na_values="?")
```

- `sep=r"\s+"` : les valeurs sont séparées par un ou plusieurs espaces ;
- `names=colonnes` : je donne moi-même le nom des colonnes, puisque le fichier n'en a pas ;
- `na_values="?"` : les `?` sont des valeurs manquantes.

**`d = ...`**
Le signe `=` range le résultat dans une **variable** appelée `d`. C'est comme une boîte avec une étiquette : le tableau lu est rangé dans la boîte `d`, et je peux le réutiliser quand je veux.

**`d.head()`**
Affiche les 5 premières lignes du tableau, pour vérifier rapidement son contenu sans afficher les 398 voitures.

---

## Le cours d'Akram : qu'est-ce que le machine learning ?

Akram est venu nous expliquer les bases du cours.

**Algorithme classique ou machine learning ?**
Dans un algorithme classique, c'est le développeur qui écrit les règles. En machine learning, la différence, c'est **la donnée** : on donne des exemples à la machine, et c'est elle qui trouve les règles.

**Séparer les données : 80 / 20**
On part de 100 % des données et on les répartit :

- **80 % pour l'entraînement** : le modèle s'exerce à prédire sur ces exemples ;
- **20 % pour le test** : on garde ces données de côté pour mesurer ses performances.

**Mesurer l'erreur**
Pour savoir si le modèle est bon, on introduit un indicateur : **E, l'erreur**. On compare les prédictions du modèle sur les 20 % de test avec les vraies valeurs. Plus l'erreur se rapproche de **zéro**, meilleur est le modèle.

> **Pour aller plus loin :** pourquoi garder 20 % de côté ? C'est comme un examen. Si les questions sont exactement les exercices faits en cours, une bonne note ne prouve rien. Un modèle testé sur les données qui lui ont servi à apprendre aura l'air excellent, mais sera peut-être mauvais sur de nouvelles voitures : c'est ce qu'on appelle le **surapprentissage**. En pratique, l'erreur n'atteint jamais zéro, on cherche à la rendre la plus petite possible.

**Le modèle : la régression linéaire**
Le modèle que nous utilisons est la **régression**, une fonction mathématique :

**y = a × x + b**

- **x** : la variable connue (par exemple le poids) ;
- **y** : ce qu'on veut prédire (la consommation) ;
- **a** : la pente, de combien y augmente quand x augmente de 1 ;
- **b** : le point de départ, la valeur de y quand x vaut 0.

Tout le travail consiste à **estimer a et b** : chercher la combinaison qui donne la plus petite erreur.

**Les outils Python**

- **pandas** : la bibliothèque de manipulation de données, pour le jour 1 → `import pandas as pd`
- Lire les données dans une variable → `data = pd.read_csv(...)`

Mes commandes pour lancer le travail :

```bash
cd ~/Bureau/lptf/projets/b1/IA/juste_conso
source .venv/bin/activate
jupyter notebook
```

---

## Déplacement du projet

J'ai déplacé le dossier du projet dans mon dossier de cours :

```bash
deactivate
cd ~
mv ~/juste_conso ~/Bureau/lptf/projets/b1/IA/
```

**Problème :** après le déplacement, Jupyter ne fonctionnait plus (`jupyter : commande introuvable`).

**Explication :** un `.venv` garde en mémoire son emplacement d'origine. Les programmes qu'il contient pointent vers l'ancien chemin, donc il ne marche plus une fois déplacé.

**Solution :** je l'ai supprimé et recréé au nouvel endroit :

```bash
cd ~/Bureau/lptf/projets/b1/IA/juste_conso
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install pandas matplotlib scikit-learn jupyter
```

> **Pour aller plus loin :** c'est pour ça qu'on ne met jamais le `.venv` sur GitHub (on l'ajoute au `.gitignore`). On partage plutôt la liste des bibliothèques dans un fichier `requirements.txt` (`pip freeze > requirements.txt`). N'importe qui peut ensuite recréer l'environnement chez lui avec `pip install -r requirements.txt`.

Désormais, pour reprendre le travail :

```bash
cd ~/Bureau/lptf/projets/b1/IA/juste_conso
source .venv/bin/activate
jupyter notebook
```

---

## Relancer les cellules depuis le début

- En rouvrant le notebook, j'ai eu l'erreur `NameError: name 'd' is not defined`.
- **Pourquoi ?** Quand Jupyter s'arrête, il garde le **texte** du code, mais il oublie les **variables** (`d`, `cars`…) créées en exécutant les cellules. Elles n'existent que dans la mémoire, tant que Jupyter tourne.
- Chaque cellule dépend des précédentes : `cars` a besoin de `d`, et `d` a besoin de `pd`. Il faut donc relancer les cellules **dans l'ordre, depuis le haut**, avec **Run → Run All Cells**.

> **Pour aller plus loin :** cette mémoire s'appelle le **kernel**. C'est le moteur Python qui exécute les cellules. Le notebook n'est que l'affichage. Redémarrer le kernel efface toutes les variables : c'est un bon test pour vérifier que mon notebook fonctionne bien de haut en bas, comme le demande le rendu.

**Ce que je retiens :** à chaque nouvelle session, j'active le `.venv`, je lance Jupyter, puis je fais **Run All** avant de continuer.

---

## Passage en unités françaises

Les données d'origine sont américaines. J'ai converti chaque colonne utile dans un nouveau tableau `cars` :

![[Pasted image 20261130145102.png]]

| Donnée                     | Unité d'origine        | Conversion    | Unité finale |
| -------------------------- | ---------------------- | ------------- | ------------ |
| Poids                      | livres (lb)            | × 0,4536      | kg           |
| Puissance                  | horsepower (hp)        | × 1,01387     | chevaux (ch) |
| Cylindrée (`displacement`) | pouces cubes           | × 16,387      | cm³          |
| Consommation               | miles par gallon (mpg) | 235,215 ÷ mpg | L/100 km     |

Exemple pour le poids :

```python
cars["weight"] = (d["weight"] * 0.4536).round().astype(int)
```

Je l'ai vérifié sur la Chevrolet Chevelle Malibu, qui pèse bien 1 589 kg.

> **Pour aller plus loin :** la consommation est la seule conversion qui n'est pas une simple multiplication. Les mpg mesurent une **distance par litre** d'essence (plus c'est grand, mieux c'est), alors que les L/100 km mesurent une **quantité d'essence par distance** (plus c'est petit, mieux c'est). Les deux sont inverses l'un de l'autre, d'où la division : 235,215 ÷ mpg.

J'ai enregistré le tableau avec `cars.to_csv("cars.csv", index=False)` (`index=False` évite d'ajouter une colonne de numéros inutile). Puis je l'ai vérifié en le relisant : **392 voitures, 6 colonnes, consommation entre 5,0 et 26,1 L/100 km**, ce qui correspond aux valeurs attendues par le sujet.

---

## Les graphiques

J'ai utilisé **matplotlib**, une bibliothèque qui sert à dessiner des graphiques, pour tracer trois **nuages de points**.

| Commande                              | Rôle                         |
| ------------------------------------- | ---------------------------- |
| `plt.scatter(x, y)`                   | Dessine un point par voiture |
| `plt.xlabel(...)` / `plt.ylabel(...)` | Nomme les axes               |
| `plt.show()`                          | Affiche le graphique         |

Dans chaque graphique :

- **axe vertical** : la consommation (L/100 km) ;
- **axe horizontal** : le poids, puis la puissance, puis la cylindrée.

### Ce que j'observe

**Le poids et la consommation**
Les voitures légères sont plutôt en bas à gauche et les plus lourdes en haut à droite : globalement, **plus une voiture est lourde, plus elle consomme**. Mais ce n'est pas une règle exacte : pour un même poids, certaines voitures consomment plus que d'autres. Le poids explique donc une grande partie de la consommation, mais pas tout.

**Vers une IA**
Les points forment un nuage allongé dans lequel on pourrait faire passer une **droite**. C'est exactement ce que sera mon IA : une droite qui suit la tendance générale sans coller parfaitement à chaque voiture. C'est pour ça qu'elle fera toujours un peu d'erreur.

**Une particularité des données**
Certains points forment des **lignes horizontales**. Elles viennent de ma conversion : les données d'origine donnent la consommation en mpg avec des nombres ronds, et chaque nombre rond devient une valeur fixe en L/100 km (235,215 ÷ mpg), partagée par plusieurs voitures.

## Netetée des graphiques, quel graphique est le plus net ?

Le graphique du poids me semble le plus net : le nuage monte de façon régulière et reste assez serré sur toute sa longueur, alors que celui de la puissance s'élargit pour les voitures puissantes et que celui de la cylindrée forme des colonnes où la consommation varie beaucoup.
