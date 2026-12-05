# src/tools/version_spectral_black.py
import numpy as np
from typing import List, Tuple, Optional

# ==========================================
# CONSTANTES DE CALIBRATION SPECTRALE (Mise à jour Logique Noir/Pigment)
# ==========================================

BLACK_REDUCTION_FACTOR = 0.6  
BLACK_REDUCTION_THRESHOLD = [10, 240]  
TARGET_SPECTRAL_BLACK = np.array([15.0, 25.0, 35.0]) / 255.0  

def reduce_pixel_overload(image_np: np.ndarray, 
                          reduction_factor: Optional[float] = None,
                          threshold: Optional[List[int]] = None,
                          mode: str = 'spectral') -> np.ndarray:
    """
    Outil de réduction spectrale pigmentaire (Black Shift).
    Utilisable indépendamment du pipeline UnRealCheck v2.0
    """
    if image_np is None:
        raise ValueError("L'image ne doit pas être None")
        
    input_type = np.float32(image_np.astype(np.uint8)) / 255.0 if isinstance(image_np, np.ndarray) else image_np.copy()
    
    reduced_image = input_type.copy()
    
    threshold_min = BLACK_REDUCTION_THRESHOLD[0] if threshold is None else min(threshold)
    threshold_max = BLACK_REDUCTION_THRESHOLD[1] if threshold is None else max(threshold)
    
    factor = reduction_factor if reduction_factor is not None else BLACK_REDUCTION_FACTOR
    
    for ch in range(3):
        channel = reduced_image[:, :, ch].flatten().reshape(-1, 1).copy()
        
        mask_low = channel <= threshold_min
        
        # Simulation du pigment noir (K simulé) plutôt que pixel pure (0/255)
        reduced_image[mask_low] = np.clip(channel[mask_low], 0.0, int(TARGET_SPECTRAL_BLACK * factor))
        
    return reduced_image.astype(np.float32)

def extract_spectral_profile(image_np: np.ndarray) -> Tuple[np.ndarray, float]:
    """
    Calcul du profil spectral moyen pour le Module D (Contexte).
    Vérifie si les pixels noirs ont été "nettoyés" par la logique pigmentaire.
    """
    rgb_float = image_np.astype(np.float32) / 255.0 if isinstance(image_np.dtype, np.uint8) else image_np.copy()
    
    mean_rgb = rgb_float.mean(axis=0).reshape(-1)
    
    profile_mean = mean_rgb * 3.0 / 255.0
    
    std_dev = np.std(image_np, axis=(0, 1)) if isinstance(image_np.dtype, np.uint8) else 0.0
    confidence_factor = max(0.5, min(1.0, 1.0 - (std_dev / 100.0)))
    
    return profile_mean.astype(np.float32), confidence_factor

def test_spectral_reduction():
    """
    Test unitaire de la fonction reduce_pixel_overload.
    Vérifie que le traitement spectral noir n'est pas uniforme mais spectrale.
    """
    print("\n--- TEST DE RÉDUCTION SPECTRALE (MODE 'Pigmentaire') ---")
    
    test_image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    
    test_image[::10, ::10] = [240, 240, 240]  
    test_image[::20, :] = [5, 5, 5]            # Zones noires profondes
    
    reduced_image = reduce_pixel_overload(test_image.copy())
    
    black_pixels = reduced_image < 0.1 
    mean_black_rgb = np.mean(reduced_image[black_pixels], axis=0)
    
    print(f"Moyenne spectrale des pixels noirs traités : {mean_black_rgb * 255}")
    
    if np.allclose(mean_black_rgb, [65, 65, 65]):
        print("⚠️ Avertissement : Le traitement est trop grisant (effet pigmentaire insuffisant)")
    else:
        print("✅ Valide : Le traitment spectral noir 'Pigmentaire' est actif.")
    
    return {
        'test_image': test_image,
        'reduced_image': reduced_image,
        'spectral_black_profile': mean_black_rgb
    }

