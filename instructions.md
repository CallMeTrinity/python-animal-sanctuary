# TD Python : Système de Gestion et Analyse de Refuge Animalier 🐕🐈
**Durée estimée : 2h30 - 3h**

## 📋 Objectifs pédagogiques
- Maîtriser les requêtes HTTP avec plusieurs APIs gratuites
- Concevoir une architecture orientée objet complexe
- Analyser des données animalières avec pandas
- Créer des visualisations pour aide à la décision
- Implémenter un système de matching adoption

## 🛠️ Prérequis et installation

```bash
pip install requests pandas matplotlib seaborn pillow faker numpy scikit-learn
```

## 📚 Structure du projet

```
animal_shelter_system/
│
├── animal_api.py          # Classes pour interagir avec les APIs
├── models.py              # Modèles Animal, Shelter, Adopter
├── data_analyzer.py       # Analyses statistiques avec pandas
├── matching_system.py     # Système de matching adoption
├── visualizer.py          # Dashboards et graphiques
├── main.py               # Programme principal
└── data/
    ├── animals.csv       # Base de données des animaux
    ├── adopters.csv      # Profils des adoptants
    └── adoptions.csv     # Historique des adoptions
```

## 🌟 APIs Gratuites Utilisées
- **Dog CEO API** : Photos et races de chiens (gratuit, sans clé)
- **Cat Facts API** : Faits sur les chats (gratuit, sans clé)
- **HTTP Cat Status** : Images de chats (gratuit, sans clé)
- **Random Fox API** : Photos de renards (gratuit, sans clé)
- **Bored API** : Activités pour animaux (adapté, gratuit)

---

## Partie 1 : APIs et Modélisation Objet (45 min)

### Exercice 1.1 : Créer les classes pour les APIs

Créez le fichier `animal_api.py` :

```python
import requests
import json
import random
from typing import List, Dict, Optional, Tuple
from datetime import datetime, timedelta
import time

class AnimalAPIClient:
    """Client pour interagir avec plusieurs APIs d'animaux"""
    
    def __init__(self):
        """
        Initialise les URLs des APIs gratuites
        """
        self.dog_api = "https://dog.ceo/api"
        self.cat_facts_api = "https://catfact.ninja"
        self.random_fox = "https://randomfox.ca/api"
        self.session = requests.Session()
        self.cache = {}
        self.rate_limit_delay = 1  # Délai entre les requêtes
        
    def get_dog_breeds(self) -> List[str]:
        """
        Récupère la liste de toutes les races de chiens
        
        À COMPLÉTER:
        - Endpoint: /breeds/list/all
        - Parser le JSON pour extraire les races
        - Gérer les sous-races (ex: "retriever": ["golden", "labrador"])
        - Retourner une liste plate de toutes les races
        """
        # TODO: Implémenter la récupération des races
        pass
    
    def get_random_dog_image(self, breed: Optional[str] = None) -> str:
        """
        Récupère une image aléatoire de chien
        
        À COMPLÉTER:
        - Si breed spécifié: /breed/{breed}/images/random
        - Sinon: /breeds/image/random
        - Retourner l'URL de l'image
        """
        # TODO: Implémenter la récupération d'image
        pass
    
    def get_cat_facts(self, limit: int = 10) -> List[Dict]:
        """
        Récupère des faits intéressants sur les chats
        
        À COMPLÉTER:
        - Endpoint: /facts?limit={limit}
        - Parser les faits
        - Ajouter un système de cache pour éviter trop de requêtes
        """
        # TODO: Implémenter la récupération de faits
        pass
    
    def generate_animal_personality(self) -> Dict[str, any]:
        """
        Génère une personnalité aléatoire pour un animal
        
        À COMPLÉTER:
        - Créer des traits: friendly, energetic, calm, playful, etc.
        - Générer des scores de 1 à 10 pour chaque trait
        - Calculer un profil global (actif, calme, social, etc.)
        """
        # TODO: Implémenter la génération de personnalité
        pass

class AnimalDataGenerator:
    """Génère des données réalistes pour les animaux du refuge"""
    
    def __init__(self, api_client: AnimalAPIClient):
        """
        À COMPLÉTER:
        - Initialiser le client API
        - Créer des listes de noms d'animaux
        - Préparer les distributions statistiques
        """
        self.api_client = api_client
        # TODO: Compléter l'initialisation
        pass
    
    def generate_animal_batch(self, count: int = 50) -> List[Dict]:
        """
        Génère un lot d'animaux avec des données réalistes
        
        À COMPLÉTER:
        - 60% chiens, 35% chats, 5% autres (lapins, oiseaux)
        - Âge distribué selon une loi normale (moyenne 3 ans, écart-type 2)
        - Statut: disponible, en cours d'adoption, quarantaine, soins
        - Conditions médicales aléatoires
        - Date d'arrivée dans les 6 derniers mois
        """
        # TODO: Implémenter la génération de données
        pass
    
    def fetch_breed_characteristics(self, species: str, breed: str) -> Dict:
        """
        Récupère ou génère les caractéristiques d'une race
        
        À COMPLÉTER:
        - Taille: small, medium, large
        - Niveau d'énergie: 1-10
        - Besoin d'exercice: 1-10
        - Compatibilité enfants/autres animaux
        - Espérance de vie
        """
        # TODO: Implémenter les caractéristiques
        pass
```

### Exercice 1.2 : Modèles de données

Créez le fichier `models.py` :

```python
from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Optional, Dict
from enum import Enum
import json

class AnimalStatus(Enum):
    """Statut de l'animal dans le refuge"""
    AVAILABLE = "available"
    PENDING_ADOPTION = "pending"
    ADOPTED = "adopted"
    QUARANTINE = "quarantine"
    MEDICAL_CARE = "medical"
    FOSTER = "foster"

class Species(Enum):
    """Types d'animaux"""
    DOG = "dog"
    CAT = "cat"
    RABBIT = "rabbit"
    BIRD = "bird"
    OTHER = "other"

@dataclass
class Animal:
    """Classe représentant un animal du refuge"""
    
    id: str
    name: str
    species: Species
    breed: str
    age_years: float
    weight_kg: float
    arrival_date: date
    status: AnimalStatus
    
    # À COMPLÉTER - Ajouter ces attributs:
    # - personality_traits: Dict[str, float]
    # - medical_history: List[str]
    # - vaccination_status: bool
    # - neutered: bool
    # - microchipped: bool
    # - special_needs: List[str]
    # - photo_url: Optional[str]
    # - adoption_fee: float
    
    def days_in_shelter(self) -> int:
        """Calcule le nombre de jours passés au refuge"""
        # TODO: Implémenter le calcul
        pass
    
    def calculate_care_cost(self) -> float:
        """
        Calcule le coût quotidien de prise en charge
        
        À COMPLÉTER:
        - Coût de base selon l'espèce
        - Suppléments pour besoins spéciaux
        - Réductions si l'animal est en famille d'accueil
        """
        # TODO: Implémenter le calcul des coûts
        pass
    
    def is_compatible_with(self, other: 'Animal') -> bool:
        """Vérifie la compatibilité avec un autre animal"""
        # TODO: Implémenter la logique de compatibilité
        pass
    
    def to_dict(self) -> Dict:
        """Convertit l'animal en dictionnaire pour pandas"""
        # TODO: Implémenter la conversion
        pass

@dataclass
class Adopter:
    """Classe représentant un adoptant potentiel"""
    
    id: str
    name: str
    age: int
    living_situation: str  # apartment, house_with_yard, farm
    experience_level: str  # beginner, intermediate, expert
    has_children: bool
    has_other_pets: bool
    work_schedule: str  # full_time, part_time, remote, retired
    
    # À COMPLÉTER - Ajouter:
    # - preferred_species: List[Species]
    # - activity_level: int (1-10)
    # - budget_monthly: float
    # - allergies: List[str]
    # - preferences: Dict[str, any]
    
    def calculate_compatibility_score(self, animal: Animal) -> float:
        """
        Calcule un score de compatibilité avec un animal (0-100)
        
        À COMPLÉTER:
        - Correspondance espèce/race
        - Compatibilité mode de vie
        - Capacité financière
        - Expérience requise
        """
        # TODO: Implémenter le scoring
        pass

@dataclass
class Shelter:
    """Classe représentant le refuge"""
    
    name: str
    capacity: Dict[Species, int]
    animals: List[Animal] = field(default_factory=list)
    adopters: List[Adopter] = field(default_factory=list)
    adoptions_history: List[Dict] = field(default_factory=list)
    
    def add_animal(self, animal: Animal) -> bool:
        """
        Ajoute un animal au refuge
        
        À COMPLÉTER:
        - Vérifier la capacité disponible
        - Assigner un ID unique
        - Mettre à jour les statistiques
        """
        # TODO: Implémenter l'ajout
        pass
    
    def process_adoption(self, animal_id: str, adopter_id: str) -> bool:
        """
        Traite une adoption
        
        À COMPLÉTER:
        - Vérifier la disponibilité de l'animal
        - Vérifier la compatibilité
        - Créer l'enregistrement d'adoption
        - Mettre à jour les statuts
        """
        # TODO: Implémenter l'adoption
        pass
    
    def get_statistics(self) -> Dict:
        """
        Calcule les statistiques du refuge
        
        À COMPLÉTER:
        - Taux d'occupation par espèce
        - Durée moyenne de séjour
        - Taux d'adoption mensuel
        - Coûts opérationnels
        """
        # TODO: Implémenter les statistiques
        pass
```

---

## Partie 2 : Analyse de données avec Pandas (45 min)

### Exercice 2.1 : Analyseur de données du refuge

Créez le fichier `data_analyzer.py` :

```python
import pandas as pd
import numpy as np
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta
import json

class ShelterDataAnalyzer:
    """Analyseur de données pour le refuge"""
    
    def __init__(self):
        self.animals_df = pd.DataFrame()
        self.adopters_df = pd.DataFrame()
        self.adoptions_df = pd.DataFrame()
        
    def load_animal_data(self, animals: List[Dict]) -> pd.DataFrame:
        """
        Charge et prépare les données des animaux
        
        À COMPLÉTER:
        - Créer le DataFrame depuis la liste
        - Convertir les dates en datetime
        - Créer des colonnes calculées (age_category, size_category)
        - Encoder les variables catégorielles
        - Gérer les valeurs manquantes
        """
        # TODO: Implémenter le chargement
        pass
    
    def analyze_population_dynamics(self) -> Dict:
        """
        Analyse la dynamique de population du refuge
        
        À COMPLÉTER:
        - Distribution par espèce et race
        - Pyramide des âges
        - Évolution temporelle des arrivées
        - Saisonnalité des abandons
        - Prédiction des arrivées futures (régression simple)
        """
        # TODO: Implémenter l'analyse de population
        pass
    
    def calculate_adoption_metrics(self) -> pd.DataFrame:
        """
        Calcule les métriques d'adoption
        
        À COMPLÉTER:
        - Temps moyen avant adoption par espèce/âge
        - Taux de succès des adoptions
        - Profil des animaux les plus/moins adoptés
        - Facteurs influençant la vitesse d'adoption
        """
        # TODO: Implémenter les métriques
        pass
    
    def identify_long_term_residents(self, threshold_days: int = 90) -> pd.DataFrame:
        """
        Identifie les animaux présents depuis longtemps
        
        À COMPLÉTER:
        - Filtrer par durée de séjour
        - Analyser les caractéristiques communes
        - Suggérer des actions (promotion, famille d'accueil)
        - Calculer le coût cumulé
        """
        # TODO: Implémenter l'identification
        pass
    
    def analyze_health_patterns(self) -> Dict:
        """
        Analyse les patterns de santé
        
        À COMPLÉTER:
        - Conditions médicales les plus fréquentes
        - Corrélation âge/problèmes de santé
        - Coûts médicaux par catégorie
        - Prédiction des besoins médicaux
        """
        # TODO: Implémenter l'analyse santé
        pass

class AdoptionPredictor:
    """Prédit les chances d'adoption"""
    
    def __init__(self, analyzer: ShelterDataAnalyzer):
        self.analyzer = analyzer
        self.model = None
        
    def prepare_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Prépare les features pour la prédiction
        
        À COMPLÉTER:
        - Encoder les variables catégorielles
        - Normaliser les variables numériques
        - Créer des features d'interaction
        - Gérer les valeurs manquantes
        """
        # TODO: Implémenter la préparation
        pass
    
    def train_adoption_model(self) -> None:
        """
        Entraîne un modèle de prédiction d'adoption
        
        À COMPLÉTER:
        - Utiliser une régression logistique simple
        - Features: âge, espèce, durée séjour, personnalité
        - Target: adopté dans les 30 jours
        - Validation croisée
        """
        # TODO: Implémenter l'entraînement
        pass
    
    def predict_adoption_probability(self, animal: Dict) -> float:
        """
        Prédit la probabilité d'adoption
        
        À COMPLÉTER:
        - Transformer les données de l'animal
        - Appliquer le modèle
        - Retourner une probabilité entre 0 et 1
        """
        # TODO: Implémenter la prédiction
        pass
    
    def recommend_actions(self, low_probability_animals: pd.DataFrame) -> List[Dict]:
        """
        Recommande des actions pour améliorer l'adoptabilité
        
        À COMPLÉTER:
        - Photos professionnelles
        - Promotion sur réseaux sociaux
        - Réduction des frais
        - Programme de socialisation
        """
        # TODO: Implémenter les recommandations
        pass
```

### Exercice 2.2 : Système de matching

Créez le fichier `matching_system.py` :

```python
import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity

class AdoptionMatcher:
    """Système de matching entre animaux et adoptants"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.weights = {
            'personality_match': 0.3,
            'lifestyle_match': 0.25,
            'experience_match': 0.2,
            'space_match': 0.15,
            'budget_match': 0.1
        }
    
    def create_compatibility_matrix(self, 
                                   animals_df: pd.DataFrame, 
                                   adopters_df: pd.DataFrame) -> pd.DataFrame:
        """
        Crée une matrice de compatibilité
        
        À COMPLÉTER:
        - Calculer les scores pour chaque paire animal-adoptant
        - Utiliser la similarité cosinus pour les traits
        - Appliquer les poids
        - Retourner une matrice M x N
        """
        # TODO: Implémenter la matrice
        pass
    
    def find_best_matches(self, 
                         adopter_id: str, 
                         n_recommendations: int = 5) -> List[Tuple[str, float]]:
        """
        Trouve les meilleurs animaux pour un adoptant
        
        À COMPLÉTER:
        - Filtrer les animaux disponibles
        - Calculer les scores de compatibilité
        - Trier et retourner les top N
        - Inclure une justification du match
        """
        # TODO: Implémenter le matching
        pass
    
    def optimize_global_matching(self) -> Dict[str, str]:
        """
        Optimise les matches globalement (problème d'affectation)
        
        À COMPLÉTER:
        - Maximiser la somme totale des compatibilités
        - Assurer qu'un animal n'est assigné qu'une fois
        - Utiliser l'algorithme hongrois simplifié
        """
        # TODO: Implémenter l'optimisation globale
        pass
    
    def explain_match(self, animal_id: str, adopter_id: str) -> Dict:
        """
        Explique pourquoi un match est bon/mauvais
        
        À COMPLÉTER:
        - Décomposer le score par critère
        - Identifier les points forts/faibles
        - Suggérer des améliorations
        """
        # TODO: Implémenter l'explication
        pass
```

---

## Partie 3 : Visualisations (30 min)

### Exercice 3.1 : Dashboard de visualisation

Créez le fichier `visualizer.py` :

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Optional, List, Dict
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec

class ShelterVisualizer:
    """Créateur de visualisations pour le refuge"""
    
    def __init__(self):
        sns.set_theme(style="whitegrid")
        self.colors = {
            'dog': '#8B4513',
            'cat': '#FF6B6B',
            'rabbit': '#4ECDC4',
            'bird': '#95E77E',
            'other': '#9B59B6'
        }
    
    def plot_population_overview(self, animals_df: pd.DataFrame):
        """
        Vue d'ensemble de la population
        
        À COMPLÉTER:
        - Diagramme en barres par espèce
        - Camembert des statuts
        - Histogramme des âges
        - Box plot des durées de séjour
        """
        # TODO: Implémenter la vue d'ensemble
        pass
    
    def plot_adoption_timeline(self, adoptions_df: pd.DataFrame):
        """
        Timeline des adoptions
        
        À COMPLÉTER:
        - Ligne temporelle des adoptions
        - Tendance avec moyenne mobile
        - Marqueurs pour événements spéciaux
        - Prévisions futures
        """
        # TODO: Implémenter la timeline
        pass
    
    def plot_compatibility_heatmap(self, compatibility_matrix: pd.DataFrame):
        """
        Heatmap des compatibilités
        
        À COMPLÉTER:
        - Heatmap animal x adoptant
        - Annotations des meilleurs matches
        - Clustering pour grouper les similaires
        """
        # TODO: Implémenter la heatmap
        pass
    
    def create_animal_profile_card(self, animal: Dict) -> plt.Figure:
        """
        Crée une carte de profil visuelle pour un animal
        
        À COMPLÉTER:
        - Photo (ou placeholder)
        - Informations de base
        - Graphique radar de personnalité
        - Badge du statut
        - QR code pour plus d'infos
        """
        # TODO: Implémenter la carte de profil
        pass
    
    def plot_cost_analysis(self, df: pd.DataFrame):
        """
        Analyse des coûts du refuge
        
        À COMPLÉTER:
        - Coûts par catégorie (nourriture, médical, etc.)
        - Évolution mensuelle
        - Coût par animal
        - ROI des programmes d'adoption
        """
        # TODO: Implémenter l'analyse des coûts
        pass
    
    def create_interactive_dashboard(self, 
                                    animals_df: pd.DataFrame,
                                    adoptions_df: pd.DataFrame) -> plt.Figure:
        """
        Dashboard interactif complet
        
        À COMPLÉTER:
        - 6-8 graphiques sur une page
        - KPIs en haut (taux occupation, adoptions/mois, etc.)
        - Graphiques principaux au centre
        - Recommandations en bas
        """
        # TODO: Implémenter le dashboard
        pass
```

---

## Partie 4 : Programme principal (30 min)

### Exercice 4.1 : Orchestration

Créez le fichier `main.py` :

```python
import os
import json
import pandas as pd
from datetime import datetime
from typing import Dict, List
import schedule
import time

from animal_api import AnimalAPIClient, AnimalDataGenerator
from models import Animal, Adopter, Shelter, Species, AnimalStatus
from data_analyzer import ShelterDataAnalyzer, AdoptionPredictor
from matching_system import AdoptionMatcher
from visualizer import ShelterVisualizer

class AnimalShelterSystem:
    """Système complet de gestion du refuge"""
    
    def __init__(self, shelter_name: str = "Happy Paws Shelter"):
        """
        À COMPLÉTER:
        - Initialiser tous les composants
        - Charger la configuration
        - Créer les dossiers nécessaires
        """
        self.shelter_name = shelter_name
        # TODO: Compléter l'initialisation
        pass
    
    def initialize_database(self, n_animals: int = 100, n_adopters: int = 30):
        """
        Initialise la base de données avec des données de test
        
        À COMPLÉTER:
        - Générer les animaux via l'API
        - Créer des profils d'adoptants fictifs
        - Simuler un historique d'adoptions
        - Sauvegarder en CSV
        """
        # TODO: Implémenter l'initialisation
        pass
    
    def daily_operations(self):
        """
        Opérations quotidiennes du refuge
        
        À COMPLÉTER:
        - Mettre à jour les statuts des animaux
        - Vérifier les animaux nécessitant une attention
        - Calculer les coûts du jour
        - Générer les matches du jour
        - Envoyer les notifications (simulé)
        """
        # TODO: Implémenter les opérations
        pass
    
    def run_matching_session(self):
        """
        Session de matching pour les visiteurs du jour
        
        À COMPLÉTER:
        - Charger les nouveaux profils d'adoptants
        - Calculer les compatibilités
        - Organiser les rencontres (ordre optimal)
        - Enregistrer les résultats
        """
        # TODO: Implémenter la session
        pass
    
    def generate_monthly_report(self) -> str:
        """
        Génère le rapport mensuel
        
        À COMPLÉTER:
        - Statistiques du mois
        - Comparaison avec mois précédent
        - Projections pour le mois suivant
        - Recommandations stratégiques
        - Format Markdown
        """
        # TODO: Implémenter le rapport
        pass
    
    def interactive_mode(self):
        """
        Mode interactif pour les employés du refuge
        
        À COMPLÉTER:
        Menu avec options:
        1. Ajouter un animal
        2. Enregistrer un adoptant
        3. Lancer un matching
        4. Voir les statistiques
        5. Générer un rapport
        6. Voir les alertes
        """
        # TODO: Implémenter le mode interactif
        pass
    
    def export_data(self, format: str = 'csv'):
        """
        Exporte toutes les données
        
        À COMPLÉTER:
        - Support CSV, JSON, Excel
        - Inclure les métadonnées
        - Compression optionnelle
        """
        # TODO: Implémenter l'export
        pass

class ShelterSimulator:
    """Simule l'évolution du refuge dans le temps"""
    
    def __init__(self, shelter_system: AnimalShelterSystem):
        self.system = shelter_system
        self.day = 0
        
    def simulate_day(self):
        """
        Simule une journée au refuge
        
        À COMPLÉTER:
        - Arrivées aléatoires d'animaux (Poisson)
        - Visites d'adoptants (distribution normale)
        - Adoptions selon compatibilités
        - Événements aléatoires (maladies, fugues, dons)
        """
        # TODO: Implémenter la simulation
        pass
    
    def run_simulation(self, days: int = 30):
        """
        Lance la simulation sur plusieurs jours
        
        À COMPLÉTER:
        - Boucle de simulation
        - Collecte des métriques
        - Graphiques d'évolution
        - Rapport de simulation
        """
        # TODO: Implémenter la simulation complète
        pass

def main():
    """Programme principal"""
    
    print("🐾 Bienvenue dans le Système de Gestion de Refuge Animalier")
    print("-" * 60)
    
    # TODO: Implémenter le programme principal
    # 1. Initialiser le système
    # 2. Charger ou générer les données
    # 3. Lancer l'analyse
    # 4. Créer les visualisations
    # 5. Générer le rapport
    # 6. Proposer le mode interactif
    
    # Exemple de structure:
    """
    system = AnimalShelterSystem()
    
    # Menu principal
    while True:
        print("\n📋 Menu Principal:")
        print("1. Initialiser la base de données")
        print("2. Lancer une session de matching")
        print("3. Voir le dashboard")
        print("4. Simuler 30 jours")
        print("5. Générer un rapport")
        print("6. Mode interactif")
        print("0. Quitter")
        
        choice = input("\nVotre choix: ")
        
        if choice == "1":
            system.initialize_database()
        elif choice == "2":
            system.run_matching_session()
        # etc...
    """
    
    print("\n✨ Merci d'avoir utilisé notre système!")

if __name__ == "__main__":
    main()
```

---

## 📝 Rendu final attendu

### Votre programme doit :

1. **Récupérer** des données depuis au moins 3 APIs gratuites
2. **Gérer** une base de 100+ animaux avec pandas
3. **Implémenter** un système de matching intelligent
4. **Analyser** les tendances et patterns d'adoption
5. **Visualiser** les données avec au moins 5 types de graphiques
6. **Simuler** l'évolution du refuge sur 30 jours
7. **Générer** un rapport complet avec recommandations

### Structure des livrables :

```
animal_shelter_system/
├── animal_api.py         # ✓ APIs fonctionnelles
├── models.py            # ✓ Classes Animal, Shelter, Adopter
├── data_analyzer.py     # ✓ Analyses pandas complètes
├── matching_system.py   # ✓ Système de matching
├── visualizer.py        # ✓ 5+ visualisations
├── main.py             # ✓ Programme intégré
├── data/
│   ├── animals.csv     # ✓ 100+ animaux
│   ├── adopters.csv    # ✓ 30+ adoptants
│   ├── adoptions.csv   # ✓ Historique
│   └── simulation.json # ✓ Résultats simulation
├── reports/
│   ├── monthly_report.md   # ✓ Rapport mensuel
│   ├── dashboard.png       # ✓ Dashboard visuel
│   └── matching_results.csv # ✓ Résultats matching
└── README.md              # ✓ Documentation
```

### Exemple de sortie console attendue :

```
🐾 Bienvenue dans le Système de Gestion de Refuge Animalier
------------------------------------------------------------

📊 Chargement des données...
✅ 112 animaux chargés
✅ 34 adoptants enregistrés
✅ APIs connectées

📈 Statistiques du jour:
- Animaux disponibles: 68
- Adoptions ce mois: 23
- Taux d'occupation: 85%
- Coût journalier: 1,245€

🎯 Matching du jour:
- 5 adoptants en visite
- 12 matches excellents trouvés
- Top match: Luna (chat) ↔ Marie D. (score: 94%)

📋 Alertes:
⚠️ 3 animaux en refuge depuis >120 jours
⚠️ Stock nourriture chats bas
✅ Tous les animaux vaccinés

Voulez-vous voir le dashboard complet? (O/N)
```

---

## 🎯 Défis bonus

1. **API Vision** : Utiliser une API de reconnaissance d'image pour détecter la race
2. **Chatbot** : Créer un assistant pour aider les adoptants
3. **Géolocalisation** : Trouver le refuge le plus proche
4. **Réseaux sociaux** : Poster automatiquement les animaux à adopter
5. **Blockchain** : Traçabilité des adoptions (simulé)
6. **IA Prédictive** : Prédire les abandons saisonniers

---

## 💡 Conseils spécifiques

### APIs gratuites utilisables :

```python
# Dog CEO API - Photos et races de chiens
# https://dog.ceo/api/breeds/image/random

# Cat Facts - Faits sur les chats  
# https://catfact.ninja/fact

# Random Fox - Photos de renards
# https://randomfox.ca/floof/

# Exemple d'utilisation:
response = requests.get("https://dog.ceo/api/breeds/list/all")
breeds = response.json()["message"]
```

### Génération de données réalistes :

```python
import random
from faker import Faker
fake = Faker('fr_FR')

# Générer des noms d'animaux
animal_names = ["Max", "Luna", "Charlie", "Bella", "Milo"]

# Générer des adoptants
adopter = {
    "name": fake.name(),
    "email": fake.email(),
    "phone": fake.phone_number(),
    "address": fake.address()
}
```

Bon courage avec ce projet passionnant ! 🐕🐈🦊