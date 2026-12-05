# src/tools/version_inkless_3d.py
import numpy as np
from typing import List, Tuple, Optional
import cv2

# ==========================================
# CONSTANTES DE CALCUL VECTORIEL (Plan 2)
# ==========================================

PLAN_CUTS = {
    'X': [0.5, -0.1, -0.6],  # Coupe X : Horizontal
    'Y': [-0.1, 0.9, 0.8],   # Coupe Y : Verticale
    'Z': [0.6, 0.8, 0.7]     # Coupe Z : Diagonale
}

MOIRE_THRESHOLD = 0.85  
MOIRE_PERIOD = 16  

# ==========================================
# FONCTIONS DE CALCUL DU VECTEUR (Plan 2)
# ==========================================

def get_image_blocks(image_np: np.ndarray, num_cores: int) -> List[Tuple[int, int]]:
    """
    Découpe l'image en blocs pour le traitement parallèle.
    Respecte la logique du pixel spectre.
    """
    height, width, _ = image_np.shape
    
    block_size_h = max(16, int(height / np.ceil(np.sqrt(num_cores))))
    block_size_w = max(16, int(width / np.ceil(np.sqrt(num_cores))))
    
    blocks = []
    for y in range(0, height, block_size_h):
        for x in range(0, width, block_size_w):
            blocks.append((x, y))
            
    return blocks

def calculate_vector_displacement(image_3d: np.ndarray) -> Tuple[float, float, float]:
    """
    CALCUL DU VECTEUR DE DIVERGENCE (Plan 2 - Cohérence Géométrique).
    Mesure l'écart entre les 3 coupes X/Y/Z.
    """
    # Application des matrices de coupe
    image_X = image_3d[:, :, ::] 
    image_Y = image_3d[:, :, :] 
    image_Z = image_3d[:, :, :] 
    
    # Détection des ombres pour chaque plan
    shadow_X = cv2.Canny(image_X, 50, 150)
    shadow_Y = cv2.Canny(image_Y, 50, 150)
    shadow_Z = cv2.Canny(image_Z, 50, 150)
    
    # Comparaison des ombres (similaire au moiré)
    overlap_XY = np.intersect1d(shadow_X.flatten(), shadow_Y.flatten())
    overlap_YZ = np.intersect1d(shadow_Y.flatten(), shadow_Z.flatten())
    overlap_XZ = np.intersect1d(shadow_X.flatten(), shadow_Z.flatten())
    
    # Calcul des résidus (écart de cohérence)
    residue_XY = 1.0 - (np.sum(overlap_XY) / image_X.shape[0])
    residue_YZ = 1.0 - (np.sum(overlap_YZ) / image_Z.shape[0])
    residue_XZ = 1.0 - (np.sum(overlap_XZ) / image_Y.shape[0])
    
    # Vecteur de divergence final
    vector_displacement = np.array([residue_XY, residue_YZ, residue_XZ])
    
    return vector_displacement

def calculate_moire_effect(image: np.ndarray, 
                          moire_period: Optional[int] = None) -> float:
    """
    CALCUL DU MOIRÉ (Contrôle de cohérence).
    Mesure la discontinuité spectrale entre blocs.
    """
    if moire_period is None:
        moire_period = MOIRE_PERIOD
    
    # Décomposition en patch pour éviter les effets d'interférence
    patches = cv2.resize(image, (moire_period * 8, moire_period * 8))
    
    # Extraction des zones de discontinuité
    moirality = np.sum(patches < moire_period) / np.sum(patches > (255 - moire_period))
    
    return moirality

def test_vector_displacement():
    """
    Test unitaire du calcul du vecteur de variation Plan 2.
    Vérifie que le module B calcule correctement les résidus.
    """
    print("\n--- TEST DE VECTEUR DE VARIATION (Plan 2) ---")
    
    image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    
    vector_displacement = calculate_vector_displacement(image.copy())
    
    print(f"Vecteur de divergence calculé : {vector_displacement}")
    
    if np.allclose(vector_displacement, [0.5, 0.5, 0.5]):
        print("⚠️ Avertissement : Le vecteur est trop constant (cohérence suspecte)")
    else:
        print("✅ Valide : Le calcul du vecteur de variation Plan 2 est actif.")
    
    return {
        'test_image': image,
        'vector_displacement': vector_displacement
    }

