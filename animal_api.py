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

        r = '/breeds/list/all'
        data = requests.get(self.dog_api + r).json()
        races = []
        for (race, subraces) in data['message'].items():
            races.append(race)
            if subraces is not []:
                for s in subraces:
                    races.append(s)

        return races

    def get_random_dog_image(self, breed: Optional[str] = None) -> str:

        if breed:
            r = f"/breed/{breed}/images/random"
        else:
            r = "/breeds/image/random"

        data = requests.get(self.dog_api + r).json()
        return data['message']

    def get_cat_facts(self, limit: int = 10) -> List[Dict]:

        r = f"/facts?limit={limit}"
        data = requests.get(self.cat_facts_api + r).json()
        return data['data']
        # TODO: Implémenter un système de cache

    def generate_animal_personality(self) -> Dict[str, any]:

        traits = {
            'friendly' :random.randint(1,10),
            'energetic' :random.randint(1,10),
            'calm' :random.randint(1,10),
            'playful' :random.randint(1,10),
            'independent' :random.randint(1,10),
            'social' :random.randint(1,10),
            'trainable' :random.randint(1,10),
            'protective' :random.randint(1,10),
            'affectionate' :random.randint(1,10),
            'curious' :random.randint(1,10)
        }

        profile = {
            'activity_level': self.calculate_activity_level(traits),
            'sociability': self.calculate_sociability(traits),
            'behavioral_profile': self.calculate_behavioral_profile(traits),
            'ideal_home': self.calculate_ideal_home(traits)
        }

        return {
            'traits': traits,
            'profile': profile
        }

    def calculate_activity_level(self, traits):
        score = (traits['energetic'] + traits['playful']) / 2

        if score >= 8:
            return "Très actif - besoin d'exercice intense"
        elif score >= 6:
            return "Actif - aime les promenades quotidiennes"
        elif score >= 4:
            return "Modérément actif - aime les jeux modérés, et les promenades occasionnelles"
        else:
            return "Calme - Activité minimale"

    def calculate_sociability(self, traits):
        human_social = (traits['friendly'] + traits['affectionate']) / 2
        animal_social = traits['social']

        if human_social >= 7 and animal_social >= 7:
            return "Très sociable - adore tout le monde"
        elif human_social >= 7 and animal_social < 5:
            return "Centré humain - préfère les humains"
        elif human_social < 5 and animal_social >= 7:
            return "Centré animal - préfère les autres animaux"
        elif traits['independent'] >= 7:
            return "Indépendant - aime être seul"
        else:
            return "Equilibré - sociable avec les humains et les animaux, s'adapte à son environnement"

    def calculate_behavioral_profile(self, traits):
        if traits['trainable'] >= 8 and traits['calm'] >= 6:
            return "Élève parfait"
        elif traits['protective'] >= 8:
            return "Gardien naturel"
        elif traits['playful'] >= 8 and traits['curious'] >= 7:
            return "Clown explorateur"
        elif traits['calm'] >= 8 and traits['affectionate'] >= 7:
            return "Câlin zen"
        elif traits['independent'] >= 8:
            return "Esprit libre"
        else:
            return "Personnalité équilibrée"

    def calculate_ideal_home(self, traits):
        """Détermine le foyer idéal basé sur la personnalité"""
        if traits['energetic'] >= 8:
            return "Famille active avec jardin"
        elif traits['calm'] >= 8 and traits['friendly'] >= 7:
            return "Parfait pour seniors ou appartement"
        elif traits['playful'] >= 8 and traits['social'] >= 7:
            return "Famille avec enfants"
        elif traits['independent'] >= 8:
            return "Personne travaillant beaucoup"
        elif traits['protective'] >= 8:
            return "Maison à surveiller"
        else:
            return "S'adapte à tout environnement"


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


a = AnimalAPIClient()
print(a.generate_animal_personality())
