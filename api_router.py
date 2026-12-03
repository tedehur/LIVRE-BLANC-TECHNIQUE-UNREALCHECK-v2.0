# src/api/api_router.py (Partiellement réécrit)

# ... (Imports)
from src.modules.context_checker import get_contextual_priors # Importation du nouveau module

@router.post("/analyze_content", response_model=PlausibilityScore)
async def analyze_content_endpoint(input_data: AnalysisInput):
    
    # ÉTAPE 0: CALIBRATION CONTEXTUELLE
    context_priors = get_contextual_priors(
        input_data.metadata, 
        input_data.context_data
    )
    
    # --- Phase de Tiling / Parallélisation ---
    # ... (Calcul des blocs de même manière)
    
    with ThreadPoolExecutor(max_workers=num_cores) as executor:
        futures = []
        for block_coords in blocks_to_process:
            # On passe désormais les priors dans chaque appel !
            # 1. Diffusion, utilisant les priors pour les formules
            futures.append(executor.submit(analyze_diffuse_coherence, patch, context_priors['L'], context_priors['rho_alb']))
            
            # 2. Ombre, utilisant le contexte pour la source
            # futures.append(executor.submit(analyze_shadow_coherence, patch, context_priors['L']))
            
            # 3. Texture, utilisant le contexte pour la coloration (l'atmosphère)
            # futures.append(executor.submit(analyze_texture_coherence, patch, block_coords, context_priors['D_atm']))

        # ... (Reste de la fusion bayésienne)
