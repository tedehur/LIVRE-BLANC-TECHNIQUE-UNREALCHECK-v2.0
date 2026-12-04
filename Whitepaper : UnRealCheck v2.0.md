# 📘 Whitepaper UnRealCheck-Engine v2.0
## Moteur de Vérification de Plausibilité Multi-Modale pour Contenu Synthétique

### Version : Octobre 2025  
### Statut : Production Prête (Proof of Concept Validé)  
### Propriétaire : [Ton Nom/Laboratoire]  

---

## 1. Résumé Exécutif
Les défenses anti-deepfake basées sur la détection d'artefacts sont fondamentalement réactives. Un système qui se contente de chercher des signatures dans l'image sera rapidement piraté par un adversaire (Red Team) capable d'optimiser le contenu pour éliminer les irrégularités connues.

UnRealCheck v2.0 propose un moteur d'analyse qui **ne cherche pas un artefact unique**. Il quantifie la distance entre le contenu analysé et l'espace des lois physiques et statistiques connues. En fusionnant :
1. La cohérence géométrique (Module B)
2. La dynamique de diffusion de la lumière (Module A)
3. La cohérence spatiale du signal spectral (Module C)

Nous transformons un problème binaire en **un score probabiliste de plausibilité**.

### Innovation Clé : Le Résidu de Cohérence
Au lieu de dire "c'est faux", le système calcule l'écart mathématique entre le signal observé et le signal prédit par les lois de la physique. L'indépendance des modules (Géométrie vs Spectre) est ce qui rend la fraude extrêmement difficile à reproduire.

---

## 2. Fondements Théoriques : L'Écart de Plausibilité
Le principe central n'est pas "Est-ce vrai ?" mais **"Quel écart entre l'image et les lois physiques attendu existe-t-il ?"**.

### Hypothèses du Système
- $H_0$ : Le contenu est authentique (Plausible).
- $H_A$ : Le contenu est synthétique (Implausible).

Le score de plausibilité $P(H_0 | I_{\text{obs}})$ est calculé en pondérant les résidus des trois modules distincts via une fusion Bayésienne.

$$ P(Plausibility) = \text{Sigmoid}\left( \sum_{i} w_i \cdot Score_i \right) $$

### 3 Modules de Vérification
| Module | Loi Physique Testée | Résidu Mesuré | Force de Détection |
|--------|----------------------|---------------|--------------------|
| **A** | Cohérence Diffuse (Lambert) | $\mathbf{R}_{\text{Lambert}}$ ($I \propto \cos \theta$) | Haute ($\lambda$ spectral) |
| **B** | Cohérence Géométrique 3D | $\mathbf{R}_{\text{Inconsistency}}$ (Vecteur X/Y/Z) | Très Forte |
| **C** | Cohérence Spectrale & Texture | $\mathbf{R}_{\text{Spectral}}(\lambda)$ | Élevée (Multi-échelle) |

### Le Principe de Résidu
Pour chaque module, on calcule le résidu comme suit :

1. **Lambert** : $I_{\text{diffuse},obs} - f(\rho, L, \theta)$
2. **Géométrie** : $\mathbf{V}_{inconsistency} = P_X - P_Y$, $P_Y - P_Z$
3. **Spectral** : $R_{Spectral}(\lambda) = I_{obs}(\lambda) - I_{theorique}(\lambda)$

Ces résidus sont non-négatifs. Plus ils sont élevés, plus le système se méfie du contenu.

---

## 3. Architecture Technique et Modules de Calcul
Le moteur est conçu comme un pipeline séquentiel et parallèle.

### Module A : L'Analyse de la Diffusion (Spectral + Lambert)
- **Objectif** : Vérifier que l'énergie diffuse suit $\propto \cos \theta$.
- **Calculs** : Séparation Speculaire/Diffuse → Calcul de Normales → Estimation du résidu spectral.

### Module B : L'Analyse de la Géométrie (Plan 2 - Indépendant)
- **Objectif** : Tester la cohérence spatiale des ombres sur les 3 plans X/Y/Z.
- **Résultat clé** : Le vecteur $\mathbf{V}_{inconsistency}$ est indépendant du spectre. Il ne dépend que de la topologie ($\nabla h$).

### Module C : L'Analyse de la Texture (Tiling Spectral)
- **Objectif** : Mesurer la cohérence des motifs entre les blocs.
- **Avantage computationnel** : Le calcul est décentralisé en parallèle (CPU Tiled).

### Contexte Environnemental (Module D)
- **Rôle** : Fournir les paramètres physiques pour les modules A, B et C.
- **Sources** : METAR (Visibilité/Humidité), LuminairesDB, GPS + Heure.

---

## 4. Implémentation Technique : Le Code Sous Test

### Stack Technologique
