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

        r =  '/breeds/list/all'
        data =  requests.get(self.dog_api+r).json()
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

        data = requests.get(self.dog_api+r).json()
        return data['message']

    def get_cat_facts(self, limit: int = 10) -> List[Dict]:

        r = f"/facts?limit={limit}"
        data = requests.get(self.cat_facts_api+r).json()
        return data['data']
        # TODO: Implémenter un système de cache

    def generate_animal_personality(self) -> Dict[str, any]:

        traits = ['friendly', 'energetic', 'calm', 'playful', 'independent', 'social', 'trainable', 'protective', 'affectionate', 'curious']
        profile = {}
        for trait in traits:
            profile[trait] = random.randint(1, 10)
        return profile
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

a = AnimalAPIClient()
print(a.generate_animal_personality())