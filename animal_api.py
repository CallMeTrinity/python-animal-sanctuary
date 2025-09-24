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
    syllables = [
        # Syllabes avec B
        'ba', 'be', 'bi', 'bo', 'bu', 'by',
        'bla', 'ble', 'bli', 'blo', 'blu',
        'bra', 'bre', 'bri', 'bro', 'bru',
        
        # Syllabes avec C
        'ca', 'ce', 'ci', 'co', 'cu', 'cy',
        'cha', 'che', 'chi', 'cho', 'chu',
        'cla', 'cle', 'cli', 'clo', 'clu',
        'cra', 'cre', 'cri', 'cro', 'cru',
        
        # Syllabes avec D
        'da', 'de', 'di', 'do', 'du', 'dy',
        'dra', 'dre', 'dri', 'dro', 'dru',
        
        # Syllabes avec F
        'fa', 'fe', 'fi', 'fo', 'fu', 'fy',
        'fla', 'fle', 'fli', 'flo', 'flu',
        'fra', 'fre', 'fri', 'fro', 'fru',
        
        # Syllabes avec G
        'ga', 'ge', 'gi', 'go', 'gu', 'gy',
        'gla', 'gle', 'gli', 'glo', 'glu',
        'gra', 'gre', 'gri', 'gro', 'gru',
        
        # Syllabes avec H
        'ha', 'he', 'hi', 'ho', 'hu', 'hy',
        
        # Syllabes avec J
        'ja', 'je', 'ji', 'jo', 'ju', 'jy',
        
        # Syllabes avec K
        'ka', 'ke', 'ki', 'ko', 'ku', 'ky',
        
        # Syllabes avec L
        'la', 'le', 'li', 'lo', 'lu', 'ly',
        
        # Syllabes avec M
        'ma', 'me', 'mi', 'mo', 'mu', 'my',
        
        # Syllabes avec N
        'na', 'ne', 'ni', 'no', 'nu', 'ny',
        
        # Syllabes avec P
        'pa', 'pe', 'pi', 'po', 'pu', 'py',
        'pla', 'ple', 'pli', 'plo', 'plu',
        'pra', 'pre', 'pri', 'pro', 'pru',
        
        # Syllabes avec Q
        'qua', 'que', 'qui', 'quo',
        
        # Syllabes avec R
        'ra', 're', 'ri', 'ro', 'ru', 'ry',
        
        # Syllabes avec S
        'sa', 'se', 'si', 'so', 'su', 'sy',
        'sha', 'she', 'shi', 'sho', 'shu',
        'spa', 'spe', 'spi', 'spo', 'spu',
        'sta', 'ste', 'sti', 'sto', 'stu',
        'stra', 'stre', 'stri', 'stro', 'stru',
        'sca', 'sce', 'sci', 'sco', 'scu',
        
        # Syllabes avec T
        'ta', 'te', 'ti', 'to', 'tu', 'ty',
        'tha', 'the', 'thi', 'tho', 'thu',
        'tra', 'tre', 'tri', 'tro', 'tru',
        
        # Syllabes avec V
        'va', 've', 'vi', 'vo', 'vu', 'vy',
        'vra', 'vre', 'vri', 'vro', 'vru',
        
        # Syllabes avec W
        'wa', 'we', 'wi', 'wo', 'wu', 'wy',
        
        # Syllabes avec X
        'xa', 'xe', 'xi', 'xo', 'xu', 'xy',
        
        # Syllabes avec Y
        'ya', 'ye', 'yi', 'yo', 'yu', 'yy',
        
        # Syllabes avec Z
        'za', 'ze', 'zi', 'zo', 'zu', 'zy',
        
        # Syllabes avec voyelles seules
        'a', 'e', 'i', 'o', 'u', 'y',
        
        # Syllabes avec sons français spécifiques
        'an', 'en', 'in', 'on', 'un', 'yn',
        'am', 'em', 'im', 'om', 'um',
        'au', 'eau', 'eu', 'ou', 'ai', 'ei', 'oi', 'ui',
        'ail', 'eil', 'euil', 'ouil',
        'aille', 'eille', 'ouille',
        'tion', 'sion', 'cion',
        'gn', 'ph', 'th', 'ch',
        'eur', 'oir', 'our', 'eur', 'air',
        
        # Terminaisons courantes
        'ment', 'tion', 'able', 'ible', 'ance', 'ence',
        'ique', 'isme', 'iste', 'esse', 'ette', 'otte',
        'ure', 'ature', 'iture', 'oire', 'aire'
        ]

    def __init__(self, api_client: AnimalAPIClient):
        """
        À COMPLÉTER:
        - Initialiser le client API
        - Créer des listes de noms d'animaux
        - Préparer les distributions statistiques
        """
        self.api_client = api_client
        self.name_list = []
        for i in range(100):
            self.name_list.append(self.generate_random_name())
        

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
    
    def generate_random_name(self) -> str: 
        nb_s = random.randint(2,4)
        name = ''
        for i in range(nb_s):
            name += self.syllables[random.randint(0,284)]
        return name
        


a = AnimalAPIClient()
d = AnimalDataGenerator(a)
