import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
import time
import os

# Créer le dossier de sortie
os.makedirs('collection_emotionnelle', exist_ok=True)

def generer_variation(nom, config, description):
    """
    Génère une variation artistique avec des paramètres spécifiques
    """
    print(f"\n{'='*60}")
    print(f"Génération : {nom}")
    print(f"Description : {description}")
    print(f"{'='*60}")
    
    debut = time.time()
    np.random.seed(config['graine'])
    
    n_particules = config['n_particules']
    n_steps = config['n_steps']
    dt = config['dt']
    
    print(f"Intégration de {n_particules} trajectoires sur {n_steps} pas de temps...")
    
    # Conditions initiales
    positions = np.random.randn(n_particules, 2) * config['dispersion_initiale']
    n_save_points = (n_steps // 3) + 1  # +1 pour éviter les dépassements
    trajectoires = np.zeros((n_particules, n_save_points, 2))
    
    # Fonction de potentiel personnalisée
    def gradient_field(x, y):
        r = np.sqrt(x**2 + y**2) + 1e-8
        theta = np.arctan2(y, x)
        
        # Paramètres émotionnels
        freq_ang = config['frequence_angulaire']
        freq_rad = config['frequence_radiale']
        decay = config['decay_radial']
        power = config['puissance_radiale']
        
        # Terme angulaire
        sin_theta = np.sin(freq_ang * theta)
        cos_theta = np.cos(freq_ang * theta)
        r_pow = r**power + 0.1
        
        # Terme radial
        cos_r = np.cos(freq_rad * r)
        exp_r = np.exp(-r / decay)
        sin_r = np.sin(freq_rad * r)
        
        # Gradient
        grad_ang_x = (freq_ang * cos_theta * y / (r**2 * r_pow) - 
                      power * sin_theta * x / (r**(power+1) * r_pow**2))
        grad_ang_y = (-freq_ang * cos_theta * x / (r**2 * r_pow) - 
                      power * sin_theta * y / (r**(power+1) * r_pow**2))
        
        grad_rad_x = config['intensite_radiale'] * (-sin_r * exp_r * freq_rad * x / r - 
                          cos_r * exp_r * x / (decay * r))
        grad_rad_y = config['intensite_radiale'] * (-sin_r * exp_r * freq_rad * y / r - 
                          cos_r * exp_r * y / (decay * r))
        
        gx = grad_ang_x + grad_rad_x
        gy = grad_ang_y + grad_rad_y
        
        return gx, gy
    
    # Intégration Euler
    save_counter = 0
    for step in range(n_steps):
        x, y = positions[:, 0], positions[:, 1]
        gx, gy = gradient_field(x, y)
        
        vitesse = np.sqrt(gx**2 + gy**2) + 1e-8
        friction = config['friction']
        
        positions[:, 0] += dt * gx * (1 - friction)
        positions[:, 1] += dt * gy * (1 - friction)
        
        if step % 3 == 0:
            trajectoires[:, save_counter, :] = positions
            save_counter += 1
    
    print(f"Intégration terminée en {time.time() - debut:.2f}s")
    
    # Rendu artistique
    print("Rendu calligraphique...")
    fig, ax = plt.subplots(figsize=(12, 12), dpi=200)
    ax.set_facecolor(config['couleur_fond'])
    
    grid_size = config['resolution']
    ink_density = np.zeros((grid_size, grid_size), dtype=np.float32)
    bbox = config['bbox']
    
    for i in range(n_particules):
        x_traj = trajectoires[i, :, 0]
        y_traj = trajectoires[i, :, 1]
        
        n_points = len(x_traj)
        decay_factors = np.exp(-np.linspace(0, config['decay_temporel'], n_points)) * config['intensite_encre']
        
        xi = ((x_traj + bbox) / (2 * bbox) * grid_size).astype(int)
        yi = ((y_traj + bbox) / (2 * bbox) * grid_size).astype(int)
        
        mask = (xi >= 0) & (xi < grid_size) & (yi >= 0) & (yi < grid_size)
        np.add.at(ink_density, (yi[mask], xi[mask]), decay_factors[mask])
    
    ink_density = gaussian_filter(ink_density, sigma=config['lissage'])
    
    p_percentile = np.percentile(ink_density, config['contraste_percentile'])
    ink_density = np.clip(ink_density / (p_percentile + 1e-8), 0, 1)
    
    ax.imshow(
        ink_density,
        cmap=config['colormap'],
        extent=[-bbox, bbox, -bbox, bbox],
        interpolation='lanczos',
        alpha=config['alpha']
    )
    
    # Typographie
    ax.text(0.5, 0.96, nom, 
            transform=ax.transAxes, ha='center', fontsize=26,
            fontfamily='serif', color=config['couleur_texte'], alpha=0.9,
            weight='bold')
    ax.text(0.5, 0.93, description, 
            transform=ax.transAxes, ha='center', fontsize=14,
            fontfamily='serif', color=config['couleur_texte'], alpha=0.7,
            style='italic')
    
    ax.set_axis_off()
    
    # Sauvegarde
    filename = f"collection_emotionnelle/{nom.lower().replace(' ', '_').replace('é', 'e').replace('è', 'e')}.png"
    plt.savefig(filename, bbox_inches='tight', pad_inches=0.3,
                facecolor=config['couleur_fond'], edgecolor='none')
    plt.close()
    
    print(f"✓ Sauvegardé : {filename}")
    print(f"Temps total : {time.time() - debut:.2f}s")
    
    return filename

# ============================================================================
# DÉFINITION DES VARIATIONS ÉMOTIONNELLES ET SENSORIELLES
# ============================================================================

variations = {
    # === ÉMOTIONS DE BASE ===
    "Sérénité": {
        'description': "Calme contemplatif et harmonie intérieure",
        'n_particules': 400,
        'n_steps': 300,
        'dt': 0.05,
        'graine': 42,
        'dispersion_initiale': 2.5,
        'frequence_angulaire': 2,
        'frequence_radiale': 1,
        'decay_radial': 4,
        'puissance_radiale': 0.5,
        'intensite_radiale': 1.5,
        'friction': 0.15,
        'resolution': 400,
        'bbox': 8.0,
        'decay_temporel': 0.8,
        'intensite_encre': 0.4,
        'lissage': 2.0,
        'contraste_percentile': 98,
        'colormap': 'Blues_r',
        'alpha': 0.9,
        'couleur_fond': '#f0f4f8',
        'couleur_texte': '#2c5282'
    },
    
    "Passion": {
        'description': "Énergie ardente et mouvement intense",
        'n_particules': 600,
        'n_steps': 250,
        'dt': 0.06,
        'graine': 17,
        'dispersion_initiale': 4.0,
        'frequence_angulaire': 5,
        'frequence_radiale': 3,
        'decay_radial': 2.5,
        'puissance_radiale': 0.8,
        'intensite_radiale': 2.5,
        'friction': 0.05,
        'resolution': 400,
        'bbox': 10.0,
        'decay_temporel': 1.2,
        'intensite_encre': 0.6,
        'lissage': 1.2,
        'contraste_percentile': 96,
        'colormap': 'Reds_r',
        'alpha': 0.95,
        'couleur_fond': '#1a0a0a',
        'couleur_texte': '#ff6b6b'
    },
    
    "Mélancolie": {
        'description': "Nostalgie douce et introspection profonde",
        'n_particules': 350,
        'n_steps': 350,
        'dt': 0.04,
        'graine': 88,
        'dispersion_initiale': 3.0,
        'frequence_angulaire': 3,
        'frequence_radiale': 1.5,
        'decay_radial': 5,
        'puissance_radiale': 0.6,
        'intensite_radiale': 1.2,
        'friction': 0.20,
        'resolution': 400,
        'bbox': 8.0,
        'decay_temporel': 1.5,
        'intensite_encre': 0.35,
        'lissage': 2.5,
        'contraste_percentile': 99,
        'colormap': 'Purples_r',
        'alpha': 0.88,
        'couleur_fond': '#1a1625',
        'couleur_texte': '#9f7aea'
    },
    
    "Euphorie": {
        'description': "Joie explosive et dynamisme rayonnant",
        'n_particules': 700,
        'n_steps': 200,
        'dt': 0.07,
        'graine': 123,
        'dispersion_initiale': 4.5,
        'frequence_angulaire': 7,
        'frequence_radiale': 4,
        'decay_radial': 2,
        'puissance_radiale': 0.9,
        'intensite_radiale': 3.0,
        'friction': 0.03,
        'resolution': 400,
        'bbox': 12.0,
        'decay_temporel': 0.6,
        'intensite_encre': 0.7,
        'lissage': 1.0,
        'contraste_percentile': 95,
        'colormap': 'YlOrRd_r',
        'alpha': 0.92,
        'couleur_fond': '#fffef0',
        'couleur_texte': '#d97706'
    },
    
    # === SENSATIONS DE BASE ===
    "Fluidité": {
        'description': "Écoulement aquatique et continuité organique",
        'n_particules': 500,
        'n_steps': 400,
        'dt': 0.04,
        'graine': 55,
        'dispersion_initiale': 3.5,
        'frequence_angulaire': 2,
        'frequence_radiale': 0.8,
        'decay_radial': 6,
        'puissance_radiale': 0.4,
        'intensite_radiale': 1.0,
        'friction': 0.12,
        'resolution': 400,
        'bbox': 8.0,
        'decay_temporel': 1.0,
        'intensite_encre': 0.45,
        'lissage': 3.0,
        'contraste_percentile': 97,
        'colormap': 'ocean_r',
        'alpha': 0.9,
        'couleur_fond': '#e6f7ff',
        'couleur_texte': '#0369a1'
    },
    
    "Turbulence": {
        'description': "Chaos contrôlé et tourbillons énergétiques",
        'n_particules': 650,
        'n_steps': 220,
        'dt': 0.065,
        'graine': 99,
        'dispersion_initiale': 5.0,
        'frequence_angulaire': 8,
        'frequence_radiale': 5,
        'decay_radial': 1.8,
        'puissance_radiale': 1.0,
        'intensite_radiale': 3.5,
        'friction': 0.02,
        'resolution': 400,
        'bbox': 11.0,
        'decay_temporel': 0.5,
        'intensite_encre': 0.65,
        'lissage': 0.8,
        'contraste_percentile': 94,
        'colormap': 'gray_r',
        'alpha': 0.95,
        'couleur_fond': '#0a0a0a',
        'couleur_texte': '#e5e5e5'
    },
    
    "Cristallin": {
        'description': "Précision géométrique et clarté structurelle",
        'n_particules': 300,
        'n_steps': 280,
        'dt': 0.045,
        'graine': 7,
        'dispersion_initiale': 2.0,
        'frequence_angulaire': 6,
        'frequence_radiale': 2,
        'decay_radial': 3.5,
        'puissance_radiale': 0.7,
        'intensite_radiale': 2.0,
        'friction': 0.18,
        'resolution': 400,
        'bbox': 7.0,
        'decay_temporel': 0.7,
        'intensite_encre': 0.5,
        'lissage': 1.5,
        'contraste_percentile': 98,
        'colormap': 'winter_r',
        'alpha': 0.92,
        'couleur_fond': '#f0fffe',
        'couleur_texte': '#0891b2'
    },
    
    "Organique": {
        'description': "Croissance naturelle et formes vivantes",
        'n_particules': 550,
        'n_steps': 320,
        'dt': 0.05,
        'graine': 33,
        'dispersion_initiale': 3.2,
        'frequence_angulaire': 4,
        'frequence_radiale': 1.2,
        'decay_radial': 4.5,
        'puissance_radiale': 0.55,
        'intensite_radiale': 1.8,
        'friction': 0.10,
        'resolution': 400,
        'bbox': 9.0,
        'decay_temporel': 1.1,
        'intensite_encre': 0.48,
        'lissage': 2.2,
        'contraste_percentile': 97,
        'colormap': 'Greens_r',
        'alpha': 0.9,
        'couleur_fond': '#f0fdf4',
        'couleur_texte': '#166534'
    },
    
    # === PREMIÈRE SÉRIE D'AJOUTS ===
    "Espoir": {
        'description': "Lumière naissante et aspiration vers le haut",
        'n_particules': 300,
        'n_steps': 350,
        'dt': 0.035,
        'graine': 789,
        'dispersion_initiale': 3.0,
        'frequence_angulaire': 2,
        'frequence_radiale': 0.5,
        'decay_radial': 8,
        'puissance_radiale': 0.3,
        'intensite_radiale': 0.8,
        'friction': 0.08,
        'resolution': 400,
        'bbox': 9.0,
        'decay_temporel': 1.8,
        'intensite_encre': 0.3,
        'lissage': 2.5,
        'contraste_percentile': 99,
        'colormap': 'YlOrBr_r',
        'alpha': 0.85,
        'couleur_fond': '#fffbf0',
        'couleur_texte': '#f59e0b'
    },
    
    "Colère": {
        'description': "Fureur torrentielle et rupture brutale",
        'n_particules': 800,
        'n_steps': 180,
        'dt': 0.075,
        'graine': 666,
        'dispersion_initiale': 2.5,
        'frequence_angulaire': 9,
        'frequence_radiale': 6,
        'decay_radial': 1.5,
        'puissance_radiale': 1.2,
        'intensite_radiale': 4.0,
        'friction': 0.01,
        'resolution': 400,
        'bbox': 10.0,
        'decay_temporel': 0.3,
        'intensite_encre': 0.75,
        'lissage': 0.5,
        'contraste_percentile': 92,
        'colormap': 'OrRd_r',
        'alpha': 0.98,
        'couleur_fond': '#0f0000',
        'couleur_texte': '#ff4500'
    },
    
    "Anxiété": {
        'description': "Agitation nerveuse et pensées tourbillonnantes",
        'n_particules': 900,
        'n_steps': 380,
        'dt': 0.055,
        'graine': 444,
        'dispersion_initiale': 1.5,
        'frequence_angulaire': 12,
        'frequence_radiale': 8,
        'decay_radial': 2,
        'puissance_radiale': 1.0,
        'intensite_radiale': 3.2,
        'friction': 0.25,
        'resolution': 400,
        'bbox': 8.5,
        'decay_temporel': 2.0,
        'intensite_encre': 0.55,
        'lissage': 1.8,
        'contraste_percentile': 96,
        'colormap': 'GnBu_r',
        'alpha': 0.9,
        'couleur_fond': '#0f172a',
        'couleur_texte': '#60a5fa'
    },
    
    "Amour": {
        'description': "Chaleur enveloppante et connexion intime",
        'n_particules': 450,
        'n_steps': 300,
        'dt': 0.038,
        'graine': 111,
        'dispersion_initiale': 2.8,
        'frequence_angulaire': 3,
        'frequence_radiale': 1.0,
        'decay_radial': 5,
        'puissance_radiale': 0.45,
        'intensite_radiale': 1.6,
        'friction': 0.06,
        'resolution': 400,
        'bbox': 8.0,
        'decay_temporel': 1.3,
        'intensite_encre': 0.42,
        'lissage': 2.0,
        'contraste_percentile': 98,
        'colormap': 'RdPu_r',
        'alpha': 0.88,
        'couleur_fond': '#fff0f7',
        'couleur_texte': '#db2777'
    },
    
    "Tristesse": {
        'description': "Pesanteur du cœur et descente lente",
        'n_particules': 250,
        'n_steps': 400,
        'dt': 0.03,
        'graine': 222,
        'dispersion_initiale': 4.0,
        'frequence_angulaire': 1,
        'frequence_radiale': 0.3,
        'decay_radial': 10,
        'puissance_radiale': 0.2,
        'intensite_radiale': 0.5,
        'friction': 0.30,
        'resolution': 400,
        'bbox': 9.0,
        'decay_temporel': 2.5,
        'intensite_encre': 0.25,
        'lissage': 3.5,
        'contraste_percentile': 99.5,
        'colormap': 'BuPu_r',
        'alpha': 0.85,
        'couleur_fond': '#0a0e1a',
        'couleur_texte': '#8b5cf6'
    },
    
    "Nostalgie": {
        'description': "Souvenir teinté de mélancolie et de douceur",
        'n_particules': 380,
        'n_steps': 360,
        'dt': 0.042,
        'graine': 555,
        'dispersion_initiale': 3.5,
        'frequence_angulaire': 2.5,
        'frequence_radiale': 0.9,
        'decay_radial': 6,
        'puissance_radiale': 0.5,
        'intensite_radiale': 1.0,
        'friction': 0.22,
        'resolution': 400,
        'bbox': 8.5,
        'decay_temporel': 1.7,
        'intensite_encre': 0.38,
        'lissage': 2.8,
        'contraste_percentile': 99,
        'colormap': 'copper_r',
        'alpha': 0.87,
        'couleur_fond': '#2c1810',
        'couleur_texte': '#d4a574'
    },
    
    "Gratitude": {
        'description': "Rayonnement du cœur et expansion douce",
        'n_particules': 420,
        'n_steps': 280,
        'dt': 0.036,
        'graine': 333,
        'dispersion_initiale': 2.2,
        'frequence_angulaire': 2,
        'frequence_radiale': 0.7,
        'decay_radial': 7,
        'puissance_radiale': 0.35,
        'intensite_radiale': 1.2,
        'friction': 0.07,
        'resolution': 400,
        'bbox': 9.5,
        'decay_temporel': 1.4,
        'intensite_encre': 0.4,
        'lissage': 2.3,
        'contraste_percentile': 98,
        'colormap': 'autumn_r',
        'alpha': 0.86,
        'couleur_fond': '#fff8e1',
        'couleur_texte': '#f59e0b'
    },
    
    "Émerveillement": {
        'description': "Émerveillement devant la beauté inattendue",
        'n_particules': 520,
        'n_steps': 250,
        'dt': 0.048,
        'graine': 777,
        'dispersion_initiale': 3.8,
        'frequence_angulaire': 6,
        'frequence_radiale': 2.5,
        'decay_radial': 3,
        'puissance_radiale': 0.75,
        'intensite_radiale': 2.2,
        'friction': 0.05,
        'resolution': 400,
        'bbox': 10.5,
        'decay_temporel': 0.9,
        'intensite_encre': 0.52,
        'lissage': 1.6,
        'contraste_percentile': 96,
        'colormap': 'plasma_r',
        'alpha': 0.91,
        'couleur_fond': '#f5f3ff',
        'couleur_texte': '#7c3aed'
    },
    
    # === DEUXIÈME SÉRIE D'AJOUTS ===
    "Résilience": {
        'description': "Force intérieure et rebondissement face à l'adversité",
        'n_particules': 480,
        'n_steps': 320,
        'dt': 0.045,
        'graine': 2048,
        'dispersion_initiale': 4.5,
        'frequence_angulaire': 4,
        'frequence_radiale': 2.2,
        'decay_radial': 3,
        'puissance_radiale': 0.65,
        'intensite_radiale': 2.4,
        'friction': 0.08,
        'resolution': 400,
        'bbox': 9.0,
        'decay_temporel': 1.1,
        'intensite_encre': 0.48,
        'lissage': 1.8,
        'contraste_percentile': 96,
        'colormap': 'cool_r',
        'alpha': 0.9,
        'couleur_fond': '#f0f9ff',
        'couleur_texte': '#0ea5e9'
    },
    
    "Doute": {
        'description': "Hésitation labyrinthique et chemins incertains",
        'n_particules': 600,
        'n_steps': 450,
        'dt': 0.032,
        'graine': 357,
        'dispersion_initiale': 2.0,
        'frequence_angulaire': 10,
        'frequence_radiale': 7,
        'decay_radial': 1.8,
        'puissance_radiale': 1.1,
        'intensite_radiale': 1.9,
        'friction': 0.28,
        'resolution': 400,
        'bbox': 7.5,
        'decay_temporel': 2.8,
        'intensite_encre': 0.35,
        'lissage': 2.9,
        'contraste_percentile': 99.2,
        'colormap': 'bone_r',
        'alpha': 0.85,
        'couleur_fond': '#1a1a1a',
        'couleur_texte': '#a3a3a3'
    },
    
    "Liberté": {
        'description': "Expansion débridée et vol ascensionnel",
        'n_particules': 380,
        'n_steps': 250,
        'dt': 0.06,
        'graine': 1789,
        'dispersion_initiale': 5.0,
        'frequence_angulaire': 1.5,
        'frequence_radiale': 0.4,
        'decay_radial': 12,
        'puissance_radiale': 0.25,
        'intensite_radiale': 0.6,
        'friction': 0.02,
        'resolution': 400,
        'bbox': 14.0,
        'decay_temporel': 0.7,
        'intensite_encre': 0.38,
        'lissage': 2.1,
        'contraste_percentile': 94,
        'colormap': 'winter_r',
        'alpha': 0.87,
        'couleur_fond': '#f0fdff',
        'couleur_texte': '#0d9488'
    },
    
    "Isolement": {
        'description': "Solitude spaciale et trajectoires éparpillées",
        'n_particules': 180,
        'n_steps': 500,
        'dt': 0.025,
        'graine': 1,
        'dispersion_initiale': 6.0,
        'frequence_angulaire': 0.8,
        'frequence_radiale': 0.2,
        'decay_radial': 15,
        'puissance_radiale': 0.15,
        'intensite_radiale': 0.3,
        'friction': 0.35,
        'resolution': 400,
        'bbox': 12.0,
        'decay_temporel': 3.0,
        'intensite_encre': 0.18,
        'lissage': 4.0,
        'contraste_percentile': 99.8,
        'colormap': 'binary_r',
        'alpha': 0.8,
        'couleur_fond': '#000000',
        'couleur_texte': '#6b7280'
    },
    
    "Créativité": {
        'description': "Improvisation colorée et associations inattendues",
        'n_particules': 750,
        'n_steps': 300,
        'dt': 0.052,
        'graine': 1920,
        'dispersion_initiale': 4.2,
        'frequence_angulaire': 8,
        'frequence_radiale': 3.5,
        'decay_radial': 2.2,
        'puissance_radiale': 0.85,
        'intensite_radiale': 2.8,
        'friction': 0.04,
        'resolution': 400,
        'bbox': 10.0,
        'decay_temporel': 0.8,
        'intensite_encre': 0.58,
        'lissage': 1.3,
        'contraste_percentile': 94,
        'colormap': 'hsv_r',
        'alpha': 0.93,
        'couleur_fond': '#fff7ed',
        'couleur_texte': '#ea580c'
    },
    
    "Méditation": {
        'description': "Centre stable et spirales contemplatives",
        'n_particules': 280,
        'n_steps': 400,
        'dt': 0.028,
        'graine': 108,
        'dispersion_initiale': 1.5,
        'frequence_angulaire': 1.2,
        'frequence_radiale': 0.6,
        'decay_radial': 8,
        'puissance_radiale': 0.3,
        'intensite_radiale': 1.0,
        'friction': 0.25,
        'resolution': 400,
        'bbox': 8.0,
        'decay_temporel': 2.2,
        'intensite_encre': 0.32,
        'lissage': 3.2,
        'contraste_percentile': 99.5,
        'colormap': 'BuGn_r',
        'alpha': 0.82,
        'couleur_fond': '#f0fdf4',
        'couleur_texte': '#059669'
    },
    
    "Excitation": {
        'description': "Frénésie joyeuse et pulsations rapides",
        'n_particules': 820,
        'n_steps': 170,
        'dt': 0.078,
        'graine': 999,
        'dispersion_initiale': 3.0,
        'frequence_angulaire': 11,
        'frequence_radiale': 6.5,
        'decay_radial': 1.3,
        'puissance_radiale': 1.3,
        'intensite_radiale': 3.8,
        'friction': 0.01,
        'resolution': 400,
        'bbox': 11.5,
        'decay_temporel': 0.4,
        'intensite_encre': 0.72,
        'lissage': 0.6,
        'contraste_percentile': 93,
        'colormap': 'spring_r',
        'alpha': 0.96,
        'couleur_fond': '#fff0f5',
        'couleur_texte': '#ec4899'
    },
    
    "Apaisement": {
        'description': "Dissolution pacifique et ondes apaisantes",
        'n_particules': 320,
        'n_steps': 450,
        'dt': 0.032,
        'graine': 7777,
        'dispersion_initiale': 2.8,
        'frequence_angulaire': 1.8,
        'frequence_radiale': 0.5,
        'decay_radial': 9,
        'puissance_radiale': 0.28,
        'intensite_radiale': 0.7,
        'friction': 0.18,
        'resolution': 400,
        'bbox': 9.0,
        'decay_temporel': 2.4,
        'intensite_encre': 0.28,
        'lissage': 3.8,
        'contraste_percentile': 99.7,
        'colormap': 'Blues_r',
        'alpha': 0.78,
        'couleur_fond': '#f0f9ff',
        'couleur_texte': '#0284c7'
    }
}

# ============================================================================
# GÉNÉRATION DE LA COLLECTION
# ============================================================================

print("\n" + "="*70)
print("GÉNÉRATION DE LA COLLECTION ÉMOTIONNELLE ET SENSORIELLE")
print("="*70)

fichiers_generes = []
temps_debut_total = time.time()

for nom, config in variations.items():
    try:
        fichier = generer_variation(nom, config, config['description'])
        fichiers_generes.append((nom, fichier))
    except Exception as e:
        print(f"✗ Erreur lors de la génération de '{nom}': {e}")

print("\n" + "="*70)
print("COLLECTION TERMINÉE")
print("="*70)
print(f"Temps total : {time.time() - temps_debut_total:.2f}s")
print(f"Nombre de variations générées : {len(fichiers_generes)}/{len(variations)}")
print("\nFichiers créés :")
for nom, fichier in fichiers_generes:
    print(f"  ✓ {nom}: {fichier}")