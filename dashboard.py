import streamlit as st
import fastf1
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time

# Configuration de la page
st.set_page_config(
    page_title="F1 Live Dashboard",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS pour optimiser l'affichage 7" (800x480)
st.markdown("""
<style>
    /* Réduction des marges globales */
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }
    
    /* Typographie optimisée */
    .big-font {
        font-size: 24px !important;
        font-weight: bold;
    }
    .medium-font {
        font-size: 18px !important;
    }
    .small-font {
        font-size: 14px !important;
    }
    
    /* Suppression des éléments Streamlit par défaut */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Couleurs de fond sombre */
    .stApp {
        background-color: #0e1117;
    }
    
    /* Style des métriques */
    [data-testid="stMetricValue"] {
        font-size: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Couleurs des équipes F1 2024
TEAM_COLORS = {
    'Red Bull Racing': '#3671C6',
    'Mercedes': '#27F4D2',
    'Ferrari': '#E8002D',
    'McLaren': '#FF8000',
    'Aston Martin': '#229971',
    'Alpine': '#FF87BC',
    'Williams': '#64C4FF',
    'RB': '#6692FF',
    'Kick Sauber': '#52E252',
    'Haas F1 Team': '#B6BABD'
}

def load_race_data(year, gp, session_type='R'):
    """Charge les données d'une course (mode simulation)"""
    with st.spinner('Chargement des données...'):
        session = fastf1.get_session(year, gp, session_type)
        session.load()
        return session

def get_live_standings(session):
    """Récupère le classement actuel"""
    try:
        results = session.results
        
        # Création du DataFrame de classement
        standings = pd.DataFrame({
            'Position': results['Position'],
            'Driver': results['Abbreviation'],
            'Team': results['TeamName'],
            'Time': results['Time'].apply(lambda x: format_time(x) if pd.notna(x) else 'DNF'),
            'Gap': results['Time'].diff().apply(lambda x: f"+{format_time(x)}" if pd.notna(x) else "")
        })
        
        standings['Gap'].iloc[0] = ""  # Leader n'a pas d'écart
        
        return standings
    except Exception as e:
        st.error(f"Erreur lors de la récupération des données: {e}")
        return None

def format_time(timedelta_obj):
    """Formate un temps en secondes"""
    if pd.isna(timedelta_obj):
        return ""
    total_seconds = timedelta_obj.total_seconds()
    return f"{total_seconds:.3f}s"

def display_driver_row(pos, driver, team, time_str, gap, is_fastest=False):
    """Affiche une ligne de pilote"""
    team_color = TEAM_COLORS.get(team, '#FFFFFF')
    
    # Couleur de fond pour le leader ou temps le plus rapide
    bg_color = "#1a1a2e" if pos % 2 == 0 else "#16213e"
    if is_fastest:
        bg_color = "#2a4a2a"
    
    html = f"""
    <div style="
        background-color: {bg_color};
        padding: 8px;
        margin: 2px 0;
        border-left: 4px solid {team_color};
        border-radius: 4px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    ">
        <div style="flex: 0.3; font-weight: bold; font-size: 16px;">P{pos}</div>
        <div style="flex: 0.5; font-weight: bold; font-size: 16px;">{driver}</div>
        <div style="flex: 1; font-size: 14px; text-align: right;">{time_str}</div>
        <div style="flex: 0.5; font-size: 14px; text-align: right; color: #ff4444;">{gap}</div>
    </div>
    """
    return html

def main():
    # Sidebar pour configuration
    with st.sidebar:
        st.title("⚙️ Configuration")
        
        mode = st.radio(
            "Mode d'affichage",
            ["🎬 Simulation", "🔴 Live (à venir)"],
            index=0
        )
        
        if mode == "🎬 Simulation":
            st.info("Mode simulation : Dernière course chargée")
            year = st.selectbox("Année", [2024, 2023], index=0)
            
            # Liste des GPs 2024
            gp_list = [
                "Bahrain", "Saudi Arabia", "Australia", "Japan", "China",
                "Miami", "Emilia Romagna", "Monaco", "Canada", "Spain",
                "Austria", "Great Britain", "Hungary", "Belgium", "Netherlands",
                "Italy", "Azerbaijan", "Singapore", "United States", "Mexico",
                "Brazil", "Las Vegas", "Qatar", "Abu Dhabi"
            ]
            gp = st.selectbox("Grand Prix", gp_list, index=23)  # Abu Dhabi par défaut
        else:
            st.warning("Mode live sera activé lors d'une course en direct")
    
    # Header principal
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        if mode == "🎬 Simulation":
            st.markdown(f'<p class="big-font">🏎️ {gp} GP {year}</p>', unsafe_allow_html=True)
        else:
            st.markdown('<p class="big-font">🔴 LIVE</p>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<p class="medium-font">RACE</p>', unsafe_allow_html=True)
    
    with col3:
        current_time = datetime.now().strftime("%H:%M")
        st.markdown(f'<p class="medium-font">{current_time}</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Chargement des données
    if mode == "🎬 Simulation":
        session = load_race_data(year, gp, 'R')
        
        if session:
            # Informations de la course
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Laps", f"{len(session.laps['LapNumber'].unique())}")
            
            with col2:
                winner = session.results.iloc[0]['Abbreviation']
                st.metric("Winner", winner)
            
            with col3:
                total_drivers = len(session.results)
                st.metric("Drivers", total_drivers)
            
            st.markdown("### 🏁 Final Classification")
            
            # Affichage du classement
            standings = get_live_standings(session)
            
            if standings is not None:
                # Container scrollable pour le classement
                standings_html = ""
                for idx, row in standings.iterrows():
                    is_fastest = idx == 0  # Le premier est le gagnant
                    standings_html += display_driver_row(
                        int(row['Position']),
                        row['Driver'],
                        row['Team'],
                        row['Time'],
                        row['Gap'],
                        is_fastest
                    )
                
                st.markdown(
                    f'<div style="height: 400px; overflow-y: auto;">{standings_html}</div>',
                    unsafe_allow_html=True
                )
            
            # Statistiques supplémentaires
            st.markdown("---")
            st.markdown("### 📊 Race Stats")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Nombre de dépassements (simulation - à améliorer avec vraies données)
                st.metric("Total Overtakes", "47")
            
            with col2:
                # Nombre d'abandons
                dnf_count = standings[standings['Time'] == 'DNF'].shape[0]
                st.metric("DNF", dnf_count)
    
    else:
        st.info("🔴 En attente d'une session live...")
        st.markdown("""
        ### Mode Live (à venir)
        
        Le mode live se connectera automatiquement aux données temps réel pendant une course.
        
        **Fonctionnalités prévues:**
        - ✅ Positions en temps réel
        - ✅ Écarts entre pilotes
        - ✅ Derniers temps au tour
        - ✅ Stratégies pneumatiques
        - ✅ Alertes Safety Car / VSC
        """)

if __name__ == "__main__":
    # Activation du cache FastF1
    fastf1.Cache.enable_cache('/tmp/fastf1_cache')
    
    main()
