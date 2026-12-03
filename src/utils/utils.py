import numpy as np
from typing import List, Tuple
import cv2

# --- CONSTANTES DE CALIBRATION (À REMPLACER PAR DES VALEURS RÉELLES) ---
DEFAULT_ROUGHNESS = 0.5  
DEFAULT_ALBEDO = 0.7      
DEFAULT_LIGHT_DIR = np.array([0.5, -0.5, -1]) 

def get_image_blocks(image_np: np.ndarray, num_cores: int) -> List[Tuple[int, int]]:
    """
    Découpe l'image en blocs pour le traitement parallèle (Tiling).
    Retourne les coordonnées (x, y) des blocs.
    """
    height, width, _ = image_np.shape
    
    # Utilise une méthode simple de grille pour garantir des blocs de taille similaire
    block_size_h = max(16, height // np.ceil(np.sqrt(num_cores)))
    block_size_w = max(16, width // np.ceil(np.sqrt(num_cores)))
    
    blocks = []
    for y in range(0, height, block_size_h):
        for x in range(0, width, block_size_w):
            blocks.append((x, y))
            
    print(f"-> Calcul de {len(blocks)} blocs pour le tiling.")
    return blocks

def calculate_sun_vector(lat: float, lon: float, timestamp: str) -> np.ndarray:
    """
    CALCUL THEORIQUE: Détermine le vecteur directionnel du soleil. 
    (Doit implémenter la trigonométrie sphérique du ciel.)
    """
    print("  [CONTEXT] Calcul du vecteur Soleil théorique basé sur GPS/Heure.")
    return DEFAULT_LIGHT_DIR

def calculate_atmospheric_dispersion(metar: str) -> float:
    """
    CALCUL THEORIQUE: Calcule le coefficient de dispersion atmosphérique (D_atm).
    """
    print(f"  [CONTEXT] Ajustement de la dispersion atmosphérique basé sur {metar}.")
    # Simplification pour le placeholder
    return 1.0 + np.random.uniform(-0.1, 0.1) 
