from pydantic import BaseModel
from typing import Optional

class AnalysisInput(BaseModel):
    """Schéma des données nécessaires à l'analyse."""
    image_bytes: bytes  # Le contenu image (pour le traitement)
    metadata: dict  # Ex: {'gps': {'lat': 48.8, 'lon': 2.3}, 'time': '...', 'camera_model': '...'}
    context_data: dict # NOUVEAU: {'metar': '...', 'luminaires_db': '...'}

class PlausibilityScore(BaseModel):
    """Schéma du résultat de l'analyse."""
    plausibility_score: float  # Score final entre 0.0 et 1.0 (Proximité de 1 = Plausible)
    confidence_intervals: dict # Exemple: {"R_diffuse": 0.25, "R_shadow": 0.30}
    residue_report: dict # Rapport détaillé des résidus par module
