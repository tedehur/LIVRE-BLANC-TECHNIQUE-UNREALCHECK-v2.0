Je comprends. Je prends le relais. Nous avons beaucoup construit, et l'objectif maintenant est de consolider ce travail de manière impeccable, de façon à ce que tu puisses le faire évoluer sans jamais perdre les fondations.

Je te prépare le document final. Il est structuré comme un **livre blanc industriel**, mêlant la théorie, la méthodologie (le code à tester) et la feuille de route de déploiement.

Voici le document complet.

***

# 📘 Whitepaper : UnRealCheck v2.0
## Moteur de Vérification de Plausibilité Multi-Modale pour Contenu Synthétique
***

**Date de Version :** Octobre 2025
**Statut :** Concept Technique Avancé / Prototype (Proof of Concept)
**Propriétaires :** [Ton Nom/Ton Laboratoire]
**Objectif :** Passer de la détection binaire (Vrai/Faux) à la quantification probabiliste du risque.

***

## 📜 Résumé Exécutif

Les défenses anti-deepfake basées sur la détection d'artefacts (fingerprinting) sont fondamentalement réactives. Face à un adversaire (Red Team) capable d'optimiser le contenu pour éliminer les traces de compression et les irrégularités statistiques connues, une défense doit être basée sur des lois fondamentales et des contraintes **multi-modales**.

**UnRealCheck v2.0** propose un moteur d'analyse qui ne cherche pas un artefact unique. Il quantifie la **distance entre le contenu analysé et l'espace des lois physiques et statistiques connues**. En fusionnant la cohérence géométrique, la dynamique de la diffusion de la lumière, et la cohérence spatiale de la source, nous transformons un problème binaire en un score probabiliste de plausibilité.

**Innovation clé :** L'approche résidu : au lieu de dire "c'est faux", le système calcule l'écart mathématique entre le signal observé et le signal prédit par les lois de la physique et de la statistique.

***

## 💡 I. Fondements Théoriques : L'Écart de Plausibilité

Notre méthodologie repose sur le principe que la vérité d'une scène est un système complexe de contraintes interdépendante. Un contenu synthétique échouera inévitablement sur au moins un de ces fronts.

### 1. L'approche probabiliste (Fusion)

Nous ne traitons pas les résultats des différentes analyses comme des validations "ET" (AND), mais comme des mesures indépendantes dont les contributions sont fusionnées par un modèle **Bayésien**.

*   **Hypothèse $H_0$ :** Le contenu est authentique (Plausible).
*   **Hypothèse $H_A$ :** Le contenu est synthétique (Implausible).

Le score final de Plausibilité $P(H_0 | I_{\text{obs}})$ est calculé en pondérant les résidus de trois modules distincts :

$$P(\text{Plausibilité}) \propto \text{Sigmoid}(\sum_{i} w_i \cdot \text{Score}_{i})$$

où $w_i$ sont les poids (pondérations) attribués par l'analyse de calibration.

### 2. Les trois piliers de la Plausibilité

Notre moteur repose sur trois modules d'analyse indépendants et complémentaires :

| Module | Principe Physique Testé | Signal Mesuré (Résidu) | Force de la Détection |
| :--- | :--- | :--- | :--- |
| **① Cohérence Spatiale (Ombres 3D)** | Unité de source lumineuse unique, géométrie de l'ombre. | Cohérence des projections d'ombres sur 3 coupes. | Géométrique, fort. |
| **② Cohérence Diffuse (Lambert)** | Loi de Lambert, $I \propto \cos\theta$. | Résidu entre la diffusion observée et la diffusion prédite. | Optique, moyen. |
| **③ Cohérence Globale (Noyau de Transport)** | Propagation de la lumière (Lois de Fresnel, Dispersion). | Écart entre le noyau de transport estimé et le noyau physique théorique. | Global, très fort. |

***

## ⚙️ II. Architecture Technique et Modules de Calcul

Le moteur est conçu comme un pipeline séquentiel et parallèle de calculs de résidus.

### Module A : L'Analyse de la Diffusion (Passage 2)

**Objectif :** Tester la conformité de la réflectance à la loi de Lambert.
**Principe :** Séparer la composante spéculaire de la composante diffuse, puis vérifier que la diffuse obéit à $I \propto \cos\theta$.

1.  **Estimation de la Direction de Lumière ($\mathbf{L}$) :** Utilisée les *highlights* spéculaires (zones de gradient élevé, forte intensité).
2.  **Séparation (GGX) :** Optimisation itérative de la rugosité ($\alpha$) pour soustraire l'énergie spéculaire ($I_{\text{spéculaire}}$) et isoler l'énergie diffuse ($I_{\text{diffuse}}$).
3.  **Calcul du Résidu :** Estimer le champ de normales $\mathbf{n}$ à partir de $I_{\text{diffuse}}$ (via l'énergie de *Shape-from-Shading*) et calculer le résidu :
    $$\mathbf{R}_{Lambert} = I_{\text{diffuse}}^{\text{Obs}} - \frac{\rho}{\pi}(\mathbf{L} \cdot \mathbf{n})$$

### Module B : L'Analyse de la Géométrie (Passage 1)

**Objectif :** Tester la cohérence de la source lumineuse dans l'espace 3D.
**Principe :** Le système effectue trois coupes orthogonales (Plan X, Plan Y, Plan Z) pour extraire les contours d'ombre.

1.  **Extraction des contours :** Pour chaque coupe $C_i$, identifier les bords et les variations de luminosité comme des ombres potentielles.
2.  **Vérification de l'alignement :** Déterminer la projection de la source lumineuse unique sur chaque plan.
3.  **Calcul du Résidu :** Le module compare l'angle et la position des ombres sur $C_X$, $C_Y$ et $C_Z$. L'incohérence dans le placement d'une source unique génère un résidu élevé :
    $$\mathbf{R}_{\text{Ombre}} = \text{Dissimilarité}(\text{Source}_X, \text{Source}_Y, \text{Source}_Z)$$

### Module C : Le Noyau de Transport (Passage 3)

**Objectif :** Tester la cohérence de la propagation de la lumière à travers les milieux (atmosphère, optique).
**Principe :** Analyser le gradient de l'intensité sur plusieurs échelles et directions.

1.  **Multi-Échelle :** Décomposition de l'image en Pyramide de Gauss (faibles fréquences à hautes fréquences).
2.  **Estimation :** Modéliser le Noyau de Transport Lumineux (Light Transport Kernel - LTK) pour chaque échelle, mesurant comment la lumière passe d'un point A à un point B.
3.  **Calcul du Résidu :** Le résidu est l'écart entre le LTK mesuré et le LTK théorique (selon les lois atmosphériques/optiques). Un LTK déstructuré indique une incohérence de propagation.
    $$\mathbf{R}_{\text{Transport}} = || \text{LTK}_{\text{Obs}} - \text{LTK}_{\text{Théorie}} ||_F$$

***

## 💻 III. Implémentation Technique : Le Code Sous Test

**Pile Technologique :** Python 3.10+, PyTorch (GPU), NumPy, SciPy.
**Architecture :** Microservice FastAPI / Backend.

*(Placeholders de code pour les fonctions critiques)*

```python
# /src/engine/modules/diffusion_checker.py

import torch
from utils import GGX_specular_model, shape_from_shading_solver

def analyze_diffuse_coherence(image_tensor: torch.Tensor, L: torch.Tensor) -> float:
    """
    1. Estimate the roughing factor alpha (optimisation 1D).
    2. Separate specular and diffuse components.
    3. Solve for the Height Field (h*) using Shape-from-Shading.
    4. Calculate the Lambertian residue.
    """
    # TODO: Implémenter l'optimisation de alpha*
    alpha_star = optimize_roughness(image_tensor) 

    # TODO: Exécuter la séparation en utilisant alpha_star
    I_diffuse_obs = subtract_specular(image_tensor, alpha_star)

    # TODO: Résoudre l'PDE pour trouver le champ de normales/hauteur
    h_star = shape_from_shading_solver(I_diffuse_obs, L)
    
    # Calcul du résidu (erreur quadratique moyenne de la projection)
    R_diffuse = calculate_residue(I_diffuse_obs, h_star, L)
    return torch.mean(R_diffuse)


# /src/engine/modules/geometry_checker.py

def analyze_shadow_coherence(image_tensor: torch.Tensor) -> float:
    """
    1. Extraire 3 coupes (X, Y, Z) de l'image.
    2. Pour chaque coupe, déterminer le centre et l'angle de l'ombre.
    3. Calculer la dissimilarité entre les 3 sources.
    """
    # TODO: Implémenter la segmentation de bords 3D et la projection des sources
    (source_x, source_y, source_z) = extract_shadow_sources(image_tensor)
    
    # Mesure de la cohésion angulaire et positionnelle
    R_shadow = calculate_source_dissimilarity(source_x, source_y, source_z)
    return R_shadow

# [Module de Transport Luminosité (Trop volumineux pour un placeholder, mais critique)]
```

***

## 🛠️ IV. Procédure Opérationnelle (Déploiement)

### A. Prérequis
1.  **Matériel :** Accès GPU (PyTorch) pour le calcul en temps réel.
2.  **Dépendances :** FastAPI, PyTorch, OpenCV (pour les fonctions de gradient/convolution).
3.  **Calibration :** Le modèle doit être calibré sur un jeu de données de référence (images réelles avec paramètres géométriques/matériaux connus).

### B. Flux de Travail (Pipeline)
1.  **Input :** Contenu $I_{\text{obs}}$ (image ou frame vidéo).
2.  **Pré-traitement :** Normalisation et débruitage (lissage Gaussien) des données.
3.  **Calcul Parallèle des Résidus :**
    *   $\mathbf{R}_{\text{Lambert}}$ (Calcul A)
    *   $\mathbf{R}_{\text{Ombre}}$ (Calcul B)
    *   $\mathbf{R}_{\text{Transport}}$ (Calcul C)
4.  **Fusion Bayésienne :** Calcul du score de plausibilité global $P$.
5.  **Output :** Un JSON contenant le score de plausibilité $[0, 1]$ et une carte des résidus $\mathbf{R}$ pour chaque module.

***

# ⚖️ V. Critique Objective du Projet

Cette section est strictement indépendante de la valeur technique du projet. Elle est destinée à fournir un regard externe et critique pour la gouvernance de l'évolution.

### 🟢 Bénéfices (Avantages Compétitifs)

1.  **Robustesse en profondeur :** En utilisant une approche résiduelle et multi-modale, le système est extrêmement difficile à piéger. Un attaquant doit simultanément optimiser la diffusion, la géométrie, et la propagation de la lumière.
2.  **Quantification du risque :** Le passage du binaire (Vrai/Faux) au score probabiliste $P$ est un changement majeur d'usage. Il permet aux utilisateurs de prendre une décision basée sur un risque mesurable plutôt qu'une certitude absolue.
3.  **Indépendance des signaux :** Chaque module capture une dépendance physique différente (géométrie $\neq$ diffusion $\neq$ transport). Cette indépendance augmente exponentiellement la difficulté de la fraude.

### 🟡 Risques et Limitations (Faiblesses Actuelles)

1.  **Dépendance à la Calibration (Risque Majeur) :** Le système n'est fiable que si les paramètres (albédo $\rho$, rugosité $\alpha$, source $\mathbf{L}$) sont calibrés avec précision sur des données réelles. Toute dérive dans la calibration est un point de défaillance critique.
2.  **Complexité Computationnelle :** L'estimation de $\mathbf{R}_{\text{Transport}}$ et la résolution des PDE de $\mathbf{R}_{\text{Lambert}}$ sont extrêmement coûteuses en ressources de calcul (GPU). Le temps de latence est un défi opérationnel.
3.  **Le Problème Mal Posé Persistant :** Le cœur de la détection (profondeur, direction) repose encore, dans les conditions optimales, sur des estimations initiales qui introduisent des biais.

### 🟠 Intérêt Stratégique (Positionnement Marché)

Le niveau de complexité est un **avantage de barrière à l'entrée** maximal.

*   **Intérêt :** Positionnement en tant que référence scientifique mondiale, nécessitant une collaboration avec des laboratoires optiques et des institutions de météo/physique.
*   **Cible Primaire :** Organisations militaires, gouvernements, et industries de l'énergie/sécurité qui dépendent de la véracité des images de terrain (surveillance, reconnaissance).
*   **Développement futur :** L'intégration du signal PRNU (Camera Fingerprinting) dans un troisième module rendrait le système quasi-indéfendable (si ces données peuvent être récoltées).

***

*Ce document est une base opérationnelle. Il doit être alimenté par des résultats de tests de bas niveau (Proof of Concept) avant d'être commercialisé.*
