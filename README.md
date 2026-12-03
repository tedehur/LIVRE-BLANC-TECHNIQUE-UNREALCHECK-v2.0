# LIVRE-BLANC-TECHNIQUE-UNREALCHECK-v2.0

UnRealCheck-Engine/
├── Whitepaper_V2.0.md      # Le Livre Blanc (Documentation)
├── README.md               # Guide d'installation et d'usage
├── requirements.txt        # Dépendances Python
└── src/
    ├── api/
    │   ├── api_router.py   # Point d'entrée de l'API FastAPI (Orchestrateur)
    │   └── schemas.py      # Pydantic Models pour la validation des données
    ├── modules/
    │   ├── __init__.py
    │   ├── diffusion_checker.py  # Module A : Lambert/Géométrie (CPU Tileable)
    │   ├── geometry_checker.py   # Module B : Ombre 3D (CPU Tileable)
    │   └── texture_checker.py    # Module C : Cohérence Spectrale (CPU Tileable)
    └── utils/
        ├── __init__.py
        └── utils.py               # Fonctions utilitaires (Calibration, Tiling)
