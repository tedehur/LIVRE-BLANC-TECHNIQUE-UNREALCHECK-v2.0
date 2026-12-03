import numpy as np
from typing import List, Tuple

# --- CONSTANTES DE CALIBRATION (Doivent être remplacées par des valeurs réelles) ---
DEFAULT_ROUGHNESS = 0.5  # Exemple de rugosité alpha*
DEFAULT_ALBEDO = 0.7      # Exemple d'albédo rho
DEFAULT_LIGHT_DIR = np.array([0.5, -0.5, -1]) # L pour Light Direction

def get_image_blocks(image_np: np.ndarray, num_cores: int) -> List[Tuple[int, int]]:
    """
    Calcule les coordonnées des blocs pour le parallélisme.
    La taille des blocs est déterminée par le nombre de cœurs disponibles.
    """
    height, width, _ = image_np.shape
    
    # On divise l'image en blocs de taille (bloc_h, bloc_w)
    block_h = height // np.sqrt(num_cores)
    block_w = width // np.sqrt(num_cores)
    
    blocks = []
    for y in range(0, height, block_h):
        for x in range(0, width, block_w):
            blocks.append((x, y))
            
    print(f"-> Calcul de {len(blocks)} blocs pour le tiling.")
    return blocks

# ... Autres fonctions utilitaires (Loading image, etc.)
