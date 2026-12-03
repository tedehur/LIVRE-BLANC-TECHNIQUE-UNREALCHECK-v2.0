# 🛡️ UnRealCheck-Engine v2.0 - Moteur de Plausibilité Multi-Modale

Ce dépôt contient le moteur de vérification de contenu synthétique de nouvelle génération, UnRealCheck. Il ne détecte pas les "deepfakes" par des signatures, mais quantifie le degré de plausibilité de l'image en la confrontant aux lois fondamentales de la physique (Optique, Géométrie, Atmosphère).

## 🚀 Fonctionnement Général

UnRealCheck fonctionne en calculant des **Résidus** (erreurs) pour trois domaines de contraintes indépendants :
1. Cohérence Diffuse (Lambert)
2. Cohérence Ombre (Géométrie 3D)
3. Cohérence Texturale (Propagation et Motif)

Ces trois résidus sont ensuite fusionnés via un modèle Bayésien pondéré, donnant le score de plausibilité $P \in [0, 1]$.

## ⚙️ Structure et Déploiement

**Architecture :** Le système utilise une approche microservice orchestrée par FastAPI, et exécute les calculs lourds en parallèle sur plusieurs cœurs CPU/GPU.

**Étapes de Calibration Cruciales :**
Avant tout test, le moteur doit être calibré sur un ensemble de données de référence (Images réelles avec conditions d'éclairage et de matériaux connus) pour fixer les poids de pondération $(\rho, \alpha, \mathbf{L})$.

## 🛠️ Instructions d'Installation

1.  **Cloner le dépôt :**
    ```bash
    git clone [URL_DU_DEPOT]
    cd UnRealCheck-Engine
    ```
2.  **Installer les dépendances :**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Démarrer l'API :**
    ```bash
    uvicorn src.api.api_router:router --reload
    ```
Le moteur est maintenant accessible via `http://127.0.0.1:8000/analyze_content`.
