#!/bin/bash

echo "🏎️  F1 Dashboard - Installation automatique pour Mac"
echo "=================================================="
echo ""

# Vérification Python
echo "📋 Vérification de Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    echo "Installe Python depuis https://www.python.org/downloads/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d ' ' -f 2)
echo "✅ Python $PYTHON_VERSION détecté"
echo ""

# Création environnement virtuel
echo "🔧 Création de l'environnement virtuel..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors de la création de l'environnement virtuel"
    exit 1
fi

echo "✅ Environnement virtuel créé"
echo ""

# Activation environnement virtuel
echo "🔌 Activation de l'environnement virtuel..."
source venv/bin/activate

# Installation dépendances
echo "📦 Installation des dépendances (cela peut prendre 2-3 minutes)..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors de l'installation des dépendances"
    exit 1
fi

echo "✅ Toutes les dépendances sont installées"
echo ""

# Création du cache FastF1
echo "📁 Création du répertoire cache FastF1..."
mkdir -p /tmp/fastf1_cache
echo "✅ Cache créé"
echo ""

echo "=================================================="
echo "✨ Installation terminée avec succès !"
echo ""
echo "Pour lancer le dashboard :"
echo "  1. source venv/bin/activate"
echo "  2. streamlit run dashboard.py"
echo ""
echo "Ou utilise le script de lancement :"
echo "  ./run.sh"
echo ""
echo "🎯 Le dashboard s'ouvrira automatiquement dans ton navigateur"
echo "=================================================="
