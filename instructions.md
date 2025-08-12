# TD Python : Tracker et Analyseur de Cryptomonnaies
**Durée estimée : 2h30 - 3h**

## 📋 Objectifs pédagogiques
- Maîtriser les requêtes HTTP et le web scraping
- Utiliser la programmation orientée objet (POO)
- Manipuler des données avec pandas
- Créer des visualisations de données
- Gérer les erreurs et les exceptions

## 🛠️ Prérequis et installation

```bash
pip install requests beautifulsoup4 pandas matplotlib seaborn lxml
```

## 📚 Structure du projet

```
crypto_tracker/
│
├── crypto_scraper.py      # Classes pour le scraping
├── data_analyzer.py        # Analyse avec pandas
├── visualizer.py          # Visualisations
├── main.py                # Programme principal
└── data/                  # Dossier pour sauvegarder les données
    └── crypto_data.csv
```

---

## Partie 1 : Web Scraping avec POO (45 min)

### Exercice 1.1 : Créer la classe de base pour le scraping

Créez le fichier `crypto_scraper.py` :

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import time
from typing import List, Dict, Optional

class CryptoScraper:
    """Classe pour scraper les données de cryptomonnaies"""
    
    def __init__(self, base_url: str = "https://api.coingecko.com/api/v3"):
        """
        Initialise le scraper avec l'URL de base de l'API
        
        Args:
            base_url: URL de base de l'API CoinGecko
        """
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.data_cache = {}
        
    def fetch_top_cryptos(self, limit: int = 20) -> List[Dict]:
        """
        Récupère les top cryptomonnaies par capitalisation
        
        À COMPLÉTER:
        - Faire une requête GET à l'endpoint /coins/markets
        - Paramètres: vs_currency=usd, order=market_cap_desc, per_page=limit
        - Gérer les erreurs de connexion
        - Retourner la liste des cryptos
        """
        # TODO: Implémenter cette méthode
        pass
    
    def fetch_crypto_details(self, crypto_id: str) -> Dict:
        """
        Récupère les détails d'une cryptomonnaie spécifique
        
        À COMPLÉTER:
        - Faire une requête à /coins/{id}
        - Extraire les informations importantes
        - Gérer le cache pour éviter trop de requêtes
        """
        # TODO: Implémenter cette méthode
        pass
```

### Exercice 1.2 : Créer une classe pour représenter une cryptomonnaie

```python
class Cryptocurrency:
    """Classe représentant une cryptomonnaie"""
    
    def __init__(self, data: Dict):
        """
        À COMPLÉTER:
        - Initialiser les attributs depuis le dictionnaire data
        - Attributs: id, symbol, name, current_price, market_cap, 
                    volume_24h, price_change_24h, etc.
        """
        # TODO: Implémenter le constructeur
        pass
    
    @property
    def price_in_euros(self) -> float:
        """Convertit le prix en euros (taux fixe pour l'exercice)"""
        # TODO: Implémenter la conversion (1 USD = 0.92 EUR)
        pass
    
    def __str__(self) -> str:
        """Représentation string de la crypto"""
        # TODO: Retourner une description formatée
        pass
    
    def to_dict(self) -> Dict:
        """Convertit l'objet en dictionnaire pour pandas"""
        # TODO: Retourner un dictionnaire avec tous les attributs
        pass
```

### Exercice 1.3 : Scraper avancé avec BeautifulSoup

```python
class WebPageScraper(CryptoScraper):
    """Extension pour scraper des pages web HTML"""
    
    def scrape_crypto_news(self, crypto_name: str) -> List[Dict]:
        """
        Scrape les dernières news d'une crypto depuis CoinDesk ou similaire
        
        À COMPLÉTER:
        - Faire une requête à une page de news
        - Parser le HTML avec BeautifulSoup
        - Extraire titre, date, résumé des articles
        """
        # TODO: Implémenter le scraping de news
        pass
    
    def extract_market_sentiment(self, html_content: str) -> str:
        """
        Analyse le sentiment du marché depuis le contenu HTML
        
        À COMPLÉTER:
        - Chercher des mots-clés (bullish, bearish, etc.)
        - Retourner un sentiment général
        """
        # TODO: Implémenter l'analyse de sentiment basique
        pass
```

---

## Partie 2 : Analyse de données avec Pandas (45 min)

### Exercice 2.1 : Créer la classe d'analyse

Créez le fichier `data_analyzer.py` :

```python
import pandas as pd
import numpy as np
from typing import List, Optional
from datetime import datetime, timedelta

class CryptoAnalyzer:
    """Classe pour analyser les données de cryptomonnaies"""
    
    def __init__(self):
        self.df = pd.DataFrame()
        self.analysis_results = {}
    
    def load_data(self, cryptos: List[Dict]) -> pd.DataFrame:
        """
        Charge les données dans un DataFrame pandas
        
        À COMPLÉTER:
        - Créer un DataFrame depuis la liste de dictionnaires
        - Nettoyer les données (gérer les valeurs manquantes)
        - Ajouter des colonnes calculées (ratios, indicateurs)
        """
        # TODO: Implémenter le chargement des données
        pass
    
    def calculate_statistics(self) -> Dict:
        """
        Calcule des statistiques sur le dataset
        
        À COMPLÉTER:
        - Moyenne, médiane, écart-type des prix
        - Corrélation entre market_cap et volume
        - Top 5 des cryptos par différents critères
        """
        # TODO: Implémenter les calculs statistiques
        pass
    
    def identify_opportunities(self, threshold: float = 0.1) -> pd.DataFrame:
        """
        Identifie les opportunités d'investissement
        
        À COMPLÉTER:
        - Filtrer les cryptos avec forte croissance
        - Calculer un score d'opportunité
        - Trier par potentiel
        """
        # TODO: Implémenter la détection d'opportunités
        pass
    
    def create_portfolio(self, budget: float = 10000, 
                        risk_level: str = "medium") -> pd.DataFrame:
        """
        Crée un portfolio optimisé selon le niveau de risque
        
        À COMPLÉTER:
        - Définir les poids selon le risk_level
        - Allouer le budget
        - Calculer les rendements attendus
        """
        # TODO: Implémenter la création de portfolio
        pass
```

### Exercice 2.2 : Analyse temporelle

```python
class TimeSeriesAnalyzer(CryptoAnalyzer):
    """Analyse des séries temporelles de crypto"""
    
    def simulate_historical_data(self, days: int = 30) -> pd.DataFrame:
        """
        Simule des données historiques pour l'analyse
        
        À COMPLÉTER:
        - Générer des prix historiques avec tendance et volatilité
        - Créer un DataFrame avec DatetimeIndex
        """
        # TODO: Implémenter la simulation
        pass
    
    def calculate_moving_averages(self, windows: List[int] = [7, 14, 30]) -> pd.DataFrame:
        """
        Calcule les moyennes mobiles
        
        À COMPLÉTER:
        - Calculer MA pour chaque fenêtre
        - Identifier les croisements
        - Générer des signaux d'achat/vente
        """
        # TODO: Implémenter les moyennes mobiles
        pass
    
    def detect_trends(self) -> Dict:
        """
        Détecte les tendances dans les données
        
        À COMPLÉTER:
        - Identifier tendances haussières/baissières
        - Calculer la force de la tendance
        - Prédire la direction future (simple)
        """
        # TODO: Implémenter la détection de tendances
        pass
```

---

## Partie 3 : Visualisation (30 min)

### Exercice 3.1 : Créer la classe de visualisation

Créez le fichier `visualizer.py` :

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Optional

class CryptoVisualizer:
    """Classe pour visualiser les données de cryptomonnaies"""
    
    def __init__(self, style: str = "darkgrid"):
        sns.set_style(style)
        self.fig_size = (12, 6)
    
    def plot_price_comparison(self, df: pd.DataFrame, top_n: int = 10):
        """
        Graphique comparatif des prix
        
        À COMPLÉTER:
        - Créer un bar plot des top N cryptos
        - Ajouter les labels et le titre
        - Colorier selon la performance
        """
        # TODO: Implémenter le graphique de comparaison
        pass
    
    def plot_correlation_matrix(self, df: pd.DataFrame):
        """
        Matrice de corrélation entre les variables
        
        À COMPLÉTER:
        - Calculer la matrice de corrélation
        - Créer une heatmap avec seaborn
        - Annoter les valeurs
        """
        # TODO: Implémenter la matrice de corrélation
        pass
    
    def plot_portfolio_allocation(self, portfolio: pd.DataFrame):
        """
        Graphique en camembert de l'allocation du portfolio
        
        À COMPLÉTER:
        - Créer un pie chart
        - Ajouter les pourcentages
        - Mettre en évidence les plus grosses positions
        """
        # TODO: Implémenter le graphique du portfolio
        pass
    
    def create_dashboard(self, df: pd.DataFrame, portfolio: pd.DataFrame):
        """
        Crée un dashboard complet avec plusieurs graphiques
        
        À COMPLÉTER:
        - Créer une figure avec subplots
        - Ajouter 4 graphiques différents
        - Sauvegarder le dashboard
        """
        # TODO: Implémenter le dashboard
        pass
```

---

## Partie 4 : Programme principal (30 min)

### Exercice 4.1 : Intégration complète

Créez le fichier `main.py` :

```python
import os
import json
from datetime import datetime
from crypto_scraper import CryptoScraper, Cryptocurrency, WebPageScraper
from data_analyzer import CryptoAnalyzer, TimeSeriesAnalyzer
from visualizer import CryptoVisualizer

class CryptoTracker:
    """Classe principale orchestrant toutes les fonctionnalités"""
    
    def __init__(self, config_file: Optional[str] = None):
        """
        À COMPLÉTER:
        - Initialiser tous les composants
        - Charger la configuration si fournie
        - Créer le dossier data s'il n'existe pas
        """
        # TODO: Implémenter l'initialisation
        pass
    
    def run_analysis_pipeline(self):
        """
        Pipeline complet d'analyse
        
        À COMPLÉTER:
        1. Scraper les données
        2. Les analyser avec pandas
        3. Créer un portfolio optimisé
        4. Générer les visualisations
        5. Sauvegarder les résultats
        """
        # TODO: Implémenter le pipeline
        pass
    
    def generate_report(self) -> str:
        """
        Génère un rapport d'analyse en markdown
        
        À COMPLÉTER:
        - Résumer les principales métriques
        - Lister les opportunités identifiées
        - Décrire le portfolio recommandé
        - Ajouter les conclusions
        """
        # TODO: Implémenter la génération de rapport
        pass
    
    def save_results(self, output_dir: str = "data"):
        """
        Sauvegarde tous les résultats
        
        À COMPLÉTER:
        - Sauvegarder les données en CSV
        - Exporter les graphiques en PNG
        - Sauvegarder le rapport en markdown
        - Créer un fichier JSON avec les méta-données
        """
        # TODO: Implémenter la sauvegarde
        pass

def main():
    """Fonction principale"""
    print("🚀 Démarrage du Crypto Tracker...")
    
    # TODO: Implémenter le programme principal
    # 1. Créer une instance de CryptoTracker
    # 2. Lancer l'analyse
    # 3. Afficher les résultats
    # 4. Gérer les erreurs
    
    print("✅ Analyse terminée!")

if __name__ == "__main__":
    main()
```

---

## 📝 Rendu final attendu

### Votre programme doit :

1. **Scraper** au moins 20 cryptomonnaies depuis l'API CoinGecko
2. **Analyser** les données avec pandas (statistiques, corrélations, tendances)
3. **Créer** un portfolio optimisé selon différents profils de risque
4. **Visualiser** les résultats avec au moins 4 types de graphiques
5. **Générer** un rapport complet en markdown

### Structure des livrables :

```
crypto_tracker/
├── crypto_scraper.py     # ✓ Classes de scraping complètes
├── data_analyzer.py      # ✓ Analyse pandas fonctionnelle
├── visualizer.py         # ✓ Au moins 4 visualisations
├── main.py              # ✓ Programme principal intégré
├── data/
│   ├── crypto_data.csv  # ✓ Données scrapées
│   ├── portfolio.csv    # ✓ Portfolio optimisé
│   └── analysis.json    # ✓ Résultats d'analyse
├── figures/
│   ├── dashboard.png    # ✓ Dashboard complet
│   └── *.png           # ✓ Graphiques individuels
└── report.md           # ✓ Rapport d'analyse

```

### Critères d'évaluation :

- **POO (30%)** : Utilisation correcte des classes, héritage, propriétés
- **Web Scraping (20%)** : Gestion des requêtes, parsing, gestion d'erreurs
- **Pandas (30%)** : Manipulation de données, calculs, transformations
- **Visualisation (10%)** : Clarté et pertinence des graphiques
- **Qualité du code (10%)** : Documentation, structure, gestion d'erreurs

---

## 🎯 Défis bonus (si vous finissez en avance)

1. **Cache intelligent** : Implémenter un système de cache avec expiration
2. **Async scraping** : Utiliser `aiohttp` pour des requêtes asynchrones
3. **Machine Learning** : Ajouter une prédiction de prix simple avec scikit-learn
4. **Interface CLI** : Créer une interface en ligne de commande avec `click`
5. **Tests unitaires** : Écrire des tests avec `pytest`
6. **API REST** : Exposer les fonctionnalités via une API Flask

---

## 💡 Conseils pour réussir

1. **Commencez simple** : Implémentez d'abord les fonctions de base avant d'ajouter la complexité
2. **Testez souvent** : Vérifiez chaque composant individuellement
3. **Gérez les erreurs** : Utilisez try/except pour les requêtes réseau
4. **Documentez** : Ajoutez des docstrings et commentaires
5. **Versionnez** : Utilisez git pour suivre vos modifications

## 📚 Ressources utiles

- [Documentation Requests](https://docs.python-requests.org/)
- [Documentation BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Documentation Pandas](https://pandas.pydata.org/docs/)
- [API CoinGecko](https://www.coingecko.com/en/api/documentation)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)

Bon courage et amusez-vous bien avec ce projet ! 🐍📊