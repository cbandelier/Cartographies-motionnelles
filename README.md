# Collection Émotionnelle & Sensorielle

Générateur d'art abstrait algorithmique qui transforme des émotions et sensations en visualisations calligraphiques uniques. Chaque œuvre est créée par l'intégration de centaines de particules dans des champs de potentiel personnalisés, produisant des motifs organiques et évocateurs.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-numpy%20%7C%20matplotlib%20%7C%20scipy-brightgreen)

## 🎨 Aperçu

Ce projet génère 17 visualisations distinctes représentant des états émotionnels (Sérénité, Passion, Mélancolie...) et des sensations (Fluidité, Turbulence, Cristallin...). Chaque image est sauvegardée en haute résolution (2400x2400px) dans un dossier dédié.

## 📦 Prérequis

```bash
numpy>=1.21.0
matplotlib>=3.5.0
scipy>=1.7.0
```

## 🚀 Installation

1. Clonez ou téléchargez le script
2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

ou manuellement :

```bash
pip install numpy matplotlib scipy
```

## 🎯 Utilisation

Exécutez simplement le script :

```bash
python collection_emotionnelle.py
```

Le programme créera automatiquement le dossier `collection_emotionnelle/` et générera les 17 variations.

### Temps de génération
- **~30-60 secondes** pour la collection complète
- **2-5 secondes** par image (dépend de votre CPU)

## 🏗️ Structure du code

```
collection_emotionnelle.py
├── Imports et configuration
├── Fonction generer_variation()          # Moteur de génération
├── Dictionnaire variations{}             # 17 configurations émotionnelles
└── Boucle de génération                  # Exécute chaque variation
```

### Fonction principale

```python
def generer_variation(nom, config, description)
```
**Paramètres :**
- `nom` : Nom de l'émotion/sensation
- `config` : Dictionnaire des paramètres artistiques
- `description` : Texte descriptif affiché sur l'image

**Processus :**
1. **Simulation physique** : Intégration de particules dans un champ de potentiel personnalisé
2. **Rendu calligraphique** : Accumulation de l'encre avec décroissance temporelle
3. **Post-traitement** : Lissage gaussien et ajustement du contraste
4. **Export** : Sauvegarde en PNG avec typographie intégrée

## ⚙️ Paramètres de configuration

Chaque émotion possède 22 paramètres contrôlant son apparence :

| Paramètre | Type | Effet | Exemple |
|-----------|------|-------|---------|
| `n_particules` | int | Nombre de trajectoires | 400-900 |
| `n_steps` | int | Longueur des traces | 180-500 |
| `frequence_angulaire` | float | Symétrie/spirales | 0.8-12 |
| `frequence_radiale` | float | Oscillations radiales | 0.2-8 |
| `intensite_radiale` | float | Force du champ | 0.3-4.0 |
| `friction` | float | Résistance (0-1) | 0.01-0.35 |
| `decay_temporel` | float | Fading des traces | 0.3-3.0 |
| `colormap` | str | Palette matplotlib | 'Reds_r', 'Blues_r'... |
| `couleur_fond` | hex | Fond de l'image | '#f0f4f8' |
| `resolution` | int | Précision de la grille | 400 (recommandé) |

## 🎭 Variations incluses

### Émotions de base
- **Sérénité** - Trajectoires douces, palette bleue apaisante
- **Passion** - Mouvements intenses, rouge ardent sur fond sombre
- **Mélancolie** - Spirales lentes, violet profond

### Sensations
- **Fluidité** - Écoulement organique, tons océaniques
- **Turbulence** - Chaos énergétique, noir et blanc contrasté
- **Cristallin** - Géométrie précise, bleu hivernal

### Émotions complexes
- **Résilience** - Rebonds dynamiques, bleu ciel
- **Doute** - Trajectoires labyrinthiques, monochrome
- **Liberté** - Expansion débridée, vert émeraude

## 🎨 Ajouter une nouvelle émotion

Éditez le dictionnaire `variations` :

```python
"MaNouvelleEmotion": {
    'description': "Description de votre émotion",
    'n_particules': 500,
    'n_steps': 300,
    'dt': 0.05,
    'graine': 123,  # Pour la reproductibilité
    # ... autres paramètres
}
```

**Conseils :**
- **Commencez** par copier une émotion proche de ce que vous voulez
- **Jouez avec** `frequence_angulaire` et `intensite_radiale` pour la forme
- **Ajustez** `decay_temporel` et `friction` pour la dynamique
- **Testez** plusieurs graines pour trouver la meilleure composition

## 🔧 Personnalisation rapide

### Changer la résolution
Modifiez le paramètre `resolution` (ex: 800 pour du 4K) :

```python
'resolution': 800,  # 4800x4800px (⚠️ +lent)
```

### Modifier la typographie
Dans `generer_variation()`, changez les propriétés `ax.text()` :

```python
ax.text(..., fontsize=30, fontfamily='sans-serif')
```

### Exporter en SVG
Remplacez `plt.savefig()` par :

```python
plt.savefig(filename.replace('.png', '.svg'), format='svg')
```

## 📁 Sorties

```
collection_emotionnelle/
├── serenite.png              # 2400x2400px
├── passion.png
├── melancolie.png
└── ... (17 fichiers au total)
```

## ⚠️ Notes techniques

- **CPU intensive** : La simulation physique utilise beaucoup de calculs
- **Mémoire** : ~500MB pour la collection complète
- **Reproductibilité** : Les graines fixent la randomisation
- **Couleurs** : Les colormaps `_r` sont inversées pour un effet calligraphique

## 🎓 Comprendre les champs de potentiel

Le champ de force est créé par :

$$
\begin{align*}
\nabla V(r,\theta) &= \underbrace{\frac{\sin(\omega_\theta \theta)}{r^p}}_{\text{Composante angulaire}} + \underbrace{I_r \cdot \cos(\omega_r r) \cdot e^{-r/\lambda}}_{\text{Composante radiale}}
\end{align*}
$$

Où :
- $\omega_\theta$ = `frequence_angulaire`
- $\omega_r$ = `frequence_radiale`
- $I_r$ = `intensite_radiale`
- $\lambda$ = `decay_radial`
- $p$ = `puissance_radiale`

## 📝 Licence

MIT License - Sentez-vous libre d'utiliser, modifier et partager ce code pour vos propres créations !

---

**Créé avec ❤️ par un artiste algorithmique**