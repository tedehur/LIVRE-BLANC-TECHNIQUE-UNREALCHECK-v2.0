from pydantic import BaseModel
from typing import Optional

class AnalysisInput(BaseModel):
    """Schéma des données nécessaires à l'analyse."""
    image_bytes: bytes  # Le contenu image (pour le traitement)
    metadata: dict  # { 'gps': {...}, 'time': '...', 'camera_model': '...' }

class PlausibilityScore(BaseModel):
    """Schéma du résultat de l'analyse."""
    plausibility_score: float  # Score final entre 0.0 et 1.0
    confidence_intervals: dict # Les intervalles de confiance pour les scores principaux
    residue_report: dict # Rapport détaillé des résidus par module
