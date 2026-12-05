# src/utils/utils.py
import numpy as np
from typing import List, Tuple, Optional

# ==========================================
# CONSTANTES DE CALIBRATION SPECTRALE (Base)
# ==========================================

BLACK_REDUCTION_FACTOR = 0.6  
BLACK_REDUCTION_THRESHOLD = [10, 240]  

# ==========================================
# UTILITAIRES DE TILING & PARALLÉLISME
# ==========================================

def get_image_blocks(image_np: np.ndarray, num_cores: int) -> List[Tuple[int, int]]:
    """
    Découpe l'image en blocs pour le traitement parallèle.
    Utilisée par les deux versions (spectrale + fausse 3D).
    """
    height, width, _ = image_np.shape
    
    block_size_h = max(16, int(height / np.ceil(np.sqrt(num_cores))))
    block_size_w = max(16, int(width / np.ceil(np.sqrt(num_cores))))
    
    blocks = []
    for y in range(0, height, block_size_h):
        for x in range(0, width, block_size_w):
            blocks.append((x, y))
            
    print(f"-> Calcul de {len(blocks)} blocs pour le tiling.")
    return blocks

# ==========================================
# FONCTIONS D'ÉLIMINATION ET DE TEST
# ==========================================

def test_spectral_vs_3d():
    """
    Test comparatif des deux versions (Spectrale vs Fausse 3D).
    Mesure la différence entre les deux approches.
    """
    print("\n--- COMPARAISON DES DEUX VERSIONS ---")
    
    image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    
    # Application du traitement spectral
    reduced_image_spectral = version_spectral_black.reduce_pixel_overload(image.copy())
    
    # Application de l'outil fausse 3D
    vector_displacement = version_inkless_3d.calculate_vector_displacement(image.copy())
    
    # Calcul de la différence (résidu entre les deux méthodes)
    residual = np.abs(reduced_image_spectral - image.copy())
    
    print(f"Résidu spectral : {np.mean(residual)}")
    print(f"Vecteur de variation Plan 2 : {vector_displacement}")
    
    return {
        'spectral_result': reduced_image_spectral,
        'vector_displacement': vector_displacement,
        'residual': residual
    }

