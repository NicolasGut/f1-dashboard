# 🏎️ F1 Live Dashboard - Prototype Mac

Dashboard temps réel optimisé pour écran 7" (800x480) - Version prototype pour développement sur Mac

## 📋 Prérequis

- macOS (testé sur 11+)
- Python 3.9 ou supérieur
- Connexion internet (pour télécharger les données F1)

## 🚀 Installation Rapide

### 1. Vérifier Python

```bash
python3 --version
# Devrait afficher Python 3.9.x ou supérieur
```

### 2. Créer un environnement virtuel

```bash
cd f1_dashboard
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

**Note** : L'installation peut prendre 2-3 minutes (FastF1 télécharge des dépendances)

## ▶️ Lancement du Dashboard

### Mode Normal (fenêtre navigateur)

```bash
streamlit run dashboard.py
```

Le dashboard s'ouvrira automatiquement dans votre navigateur à `http://localhost:8501`

### Mode Simulation 7" (pour tester le rendu final)

Pour simuler l'affichage sur un écran 7", ouvre les DevTools de Chrome :
1. Lance le dashboard normalement
2. Ouvre Chrome DevTools (Cmd + Option + I)
3. Clique sur l'icône "Toggle device toolbar" (Cmd + Shift + M)
4. Choisis "Responsive" et configure :
   - **Largeur** : 800px
   - **Hauteur** : 480px

## 🎮 Utilisation

### Mode Simulation (actuel)

- **Sidebar gauche** : Choix de l'année et du Grand Prix
- **Affichage** : Classement final de la course sélectionnée
- **Données** : Réelles, issues de FastF1

**Courses disponibles** : Toutes les courses 2023-2024

### Navigation

- Sélectionne un GP dans la sidebar
- Le classement se charge automatiquement
- Scrolle pour voir tous les pilotes

## 📁 Structure du Projet

```
f1_dashboard/
├── dashboard.py          # Application principale
├── requirements.txt      # Dépendances Python
└── README.md            # Ce fichier
```

## 🎨 Personnalisation

### Changer les couleurs d'équipe

Édite le dictionnaire `TEAM_COLORS` dans `dashboard.py` (ligne ~50)

### Modifier la mise en page

Le CSS personnalisé se trouve dans `st.markdown()` (ligne ~15)

### Ajouter des statistiques

Ajoute tes métriques dans la section "Race Stats" (ligne ~200+)

## 🐛 Résolution de Problèmes

### Erreur "ModuleNotFoundError"

```bash
# Vérifie que l'environnement virtuel est activé
source venv/bin/activate
# Réinstalle les dépendances
pip install -r requirements.txt
```

### Erreur de téléchargement FastF1

```bash
# Vérifie ta connexion internet
# FastF1 télécharge ~100MB de données au premier lancement
# Les données sont ensuite cachées localement
```

### Dashboard très lent au premier lancement

C'est normal ! FastF1 télécharge les données de la course.
- Premier lancement : 30-60 secondes
- Lancements suivants : 5-10 secondes (cache activé)

### Le cache se trouve où ?

`/tmp/fastf1_cache/` - environ 500MB après quelques courses chargées

## 🔄 Prochaines Étapes

### Phase 1 : Améliorer le prototype (Mac)
- [ ] Ajouter graphique de performance
- [ ] Afficher stratégies pneumatiques
- [ ] Système de refresh auto
- [ ] Mode "battle" (focus sur un duel)

### Phase 2 : Préparation Raspberry Pi
- [ ] Optimiser performances (réduire utilisation CPU)
- [ ] Tester sur résolution exacte 800x480
- [ ] Mode plein écran automatique
- [ ] Boutons physiques pour navigation

### Phase 3 : Mode Live
- [ ] Connexion timing live FastF1
- [ ] Refresh temps réel (15-30s)
- [ ] Notifications événements (Safety Car, etc.)

## 💡 Conseils

### Pour développer efficacement

1. **Garde le terminal ouvert** : Streamlit se recharge automatiquement à chaque modification
2. **Teste sur petit écran** : Utilise DevTools pour valider le rendu 7"
3. **Commente ton code** : Tu reviendras dessus pour la version Raspberry

### Pour tester différents GP

Les plus spectaculaires pour tester :
- **Monaco 2024** : Circuit urbain, dépassements rares
- **Brazil 2024** : Course folle, nombreux rebondissements
- **Las Vegas 2023** : Course de nuit

## 📊 Données Disponibles (FastF1)

- ✅ Classements finaux
- ✅ Temps au tour
- ✅ Positions lap par lap
- ✅ Stratégies pneumatiques
- ✅ Données télémétriques (vitesse, throttle, etc.)
- ⏳ Live timing (délai 15-30s pendant course)

## 🎯 Objectif Final

Ce prototype servira de base pour :
1. Valider l'UX sur petit écran
2. Tester les fonctionnalités souhaitées
3. Optimiser avant portage Raspberry Pi
4. Créer un objet démontrable pour portfolio

---

**Créé par Nicolas Gut** | Dashboard F1 Temps Réel
*Prototype v0.1 - En développement*
