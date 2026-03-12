# NextBuy - WARIBANA

Ce dépot contient un Projet de Data Science autour de gestion de catalogue de vente.
<br>
Après Nettoyage et Exploration des données -> Analyse et Visualisation -> Construction de modèles -> Dashboard.

## Contenu du dépot
```bash
.
└── nextbuy/                    # Dossier projet
    ├── README.md               # Documentation du projet
    ├── app.py                  # Dashboard Dash
    ├── catalogue.parquet       # Données pré-processées (après Notebook)
    ├── notebook.ipynb          # Notebook EDA + ML
    ├── requirements.txt        # Dépendances Python
    ├── assets/                 # Dossier dashboard frontend
    │   ├── dashboard.css       # CSS Dashboard
    │   ├── dashboard.html      # HTML Dashboard
    │   ├── dashboard.js        # JS (Animations/logiques) Dashboard
    │   └── dashboard_data.json # Données pour le Dashboard (après Run Notebook)
    └── data/                   # Données brutes (non répertoriées)
        ├── aisles.csv          # Données brutes aisles
        ├── departments.csv     # Données brutes departments
        ├── order_products.csv  # Données brutes order_products
        ├── orders.csv          # Données brutes orders
        └── products.csv        # Données brutes products
```

## Prérequis

- `python3`
- `pip`

## Installation & Lancement
```bash
### Installation

# Clôner le dépot
git clone git@github.com:EpitechBachelorPromo2028/B-DAT-201-PAR-2-1-nextbuy-1.git
# Aller dans le répertoire
cd git@github.com:EpitechBachelorPromo2028/B-DAT-201-PAR-2-1-nextbuy-1.git
cd nextbuy/
### Créer l'environnement virtuel & installer les dépendances

# Créer l'environnement virtuel
python3 -m venv .venv
# Lancer l'environnement virtuel
source .venv/bin/activate
# Installer les dépendances
pip install -r requirements.txt

### Lancement

# Lancer l'environnement virtuel avec les dépendances
source .venv/bin/activate
# Lancer le Notebook - un dossier data/ (contenant les .csv doit exister)
jupyter nbconvert --to notebook --execute --inplace notebook.ipynb
# Lancer l'application Dash
python app.py
# Suivre l'URL local -> http://localhost:8500/ - par défault
```

## Utilisation de l'app

L'application propose :
- Un **dashboard** avec différentes *charts* de visualisation
- Un *menu déroulant* regroupant l'ensemble des différentes **données accessibles**
- Des **KPIs** indicateurs de *données clés*
- Des **filtres** par *périodes / rayons / produits*
- Un **module de prédiction** <!--directement rattaché à la *Search Bar*-->
<!--- Différents boutons *d'export* en Image ou PDF déjà prêt pour les rapports-->


## Licence

Contributeurs :  [Amed Bakayoko](https://github.com/amd1-7), [Ahmed Nour Meziane](https://github.com/ahmednourmeziane48-ui), [Yohann Falana](https://github.com/yohanntazei)