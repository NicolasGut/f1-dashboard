#!/bin/bash

echo "🏎️  Lancement du F1 Dashboard..."
echo ""

# Vérification que l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo "❌ Environnement virtuel non trouvé"
    echo "Lance d'abord : ./setup.sh"
    exit 1
fi

# Activation environnement virtuel
source venv/bin/activate

# Lancement Streamlit
echo "🚀 Démarrage du serveur Streamlit..."
echo "Le dashboard va s'ouvrir dans ton navigateur"
echo ""
echo "Pour arrêter : Ctrl+C"
echo "=================================================="
echo ""

streamlit run dashboard.py
