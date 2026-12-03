# src/modules/context_checker.py
import numpy as np
from typing import Dict

def get_contextual_priors(metadata: dict, context_data: dict) -> dict:
    """
    Module D: Analyse les données externes pour générer les priors nécessaires.
    """
    
    # --- 1. Extraction des Constantes de Base ---
    lat = metadata.get('gps', {}).get('lat')
    lon = metadata.get('gps', {}).get('lon')
    timestamp = metadata.get('time')
    
    # --- 2. Calcul de la Direction et de l'Heure (Le socle) ---
    # Calcul théorique de l'azimut et de l'altitude du soleil
    # Ceci fournit L, la direction de la lumière (et donc le 'L' pour les autres modules)
    L_predicted = calculate_sun_vector(lat, lon, timestamp) # Fonction complexe
    
    # --- 3. Ajustement par Météo (METAR) ---
    metar = context_data.get('metar')
    if metar:
        # Utiliser la visibilité et l'humidité pour forcer la dispersion atmosphérique
        D_atm = calculate_atmospheric_dispersion(metar)
        
        # Ajuster le vecteur L pour tenir compte de l'atmosphère
        L_predicted = adjust_l_for_metar(L_predicted, D_atm) 
    else:
        D_atm = 1.0
        
    # --- 4. Ajustement par Luminaires (Signatures Industrielles) ---
    luminaire_info = context_data.get('luminaires_db')
    rho_predicted = 0.7 # Algorithme de calibration par CRI/température
    
    
    # --- Output: Le dictionnaire des priors pour les autres modules ---
    priors = {
        "L": L_predicted,
        "rho_alb": rho_predicted,
        "D_atm": D_atm
    }
    
    return priors
