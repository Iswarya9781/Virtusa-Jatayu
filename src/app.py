import streamlit as st
import folium
from streamlit_folium import st_folium
import json
import math
import heapq
import pandas as pd
import random
from datetime import datetime

# ============================================
# CONFIGURATION
# ============================================

TN_CENTER = [10.95, 78.65]
DEFAULT_ZOOM = 7
SEARCH_RADIUS_KM = 20

# Visual Colors
COLOR_USER = "#3498db"
COLOR_TOWER = "#8b5cf6"
COLOR_TOWER_SELECTED = "#dc2626"
COLOR_PATH = "#e74c3c"
COLOR_PATH_OTHER = "#94a3b8"
COLOR_CONNECTOR = "#ffffff"
COLOR_CONNECTOR_OTHER = "#cbd5e1"
COLOR_RADIUS = "#0ea5e9"

# ============================================
# COMPREHENSIVE TAMIL NADU DISTRICTS DATABASE
# ============================================

TAMIL_NADU_DISTRICTS = {
    'Chennai': {'lat': 13.0827, 'lon': 80.2707, 'status': 'developed metro', 'fiber': 520, 'trench': 143, 'conn': 975, 'fixed': 32500},
    'Avadi': {'lat': 13.0725, 'lon': 80.1018, 'status': 'developed metro', 'fiber': 510, 'trench': 140, 'conn': 960, 'fixed': 31500},
    'Tambaram': {'lat': 12.9249, 'lon': 80.1274, 'status': 'developed metro', 'fiber': 505, 'trench': 138, 'conn': 955, 'fixed': 31200},
    'Ambattur': {'lat': 13.1019, 'lon': 80.1593, 'status': 'developed metro', 'fiber': 515, 'trench': 142, 'conn': 970, 'fixed': 31800},
    'Porur': {'lat': 13.0403, 'lon': 80.1627, 'status': 'developed metro', 'fiber': 510, 'trench': 140, 'conn': 960, 'fixed': 31500},
    'Velachery': {'lat': 12.9794, 'lon': 80.2184, 'status': 'developed metro', 'fiber': 518, 'trench': 145, 'conn': 980, 'fixed': 32000},
    'Anna Nagar': {'lat': 13.0866, 'lon': 80.2102, 'status': 'developed metro', 'fiber': 522, 'trench': 146, 'conn': 985, 'fixed': 32500},
    'Adyar': {'lat': 13.0067, 'lon': 80.2572, 'status': 'developed metro', 'fiber': 520, 'trench': 143, 'conn': 975, 'fixed': 32500},
    'Guindy': {'lat': 13.0066, 'lon': 80.2206, 'status': 'developed metro', 'fiber': 521, 'trench': 144, 'conn': 978, 'fixed': 32600},
    'T Nagar': {'lat': 13.0418, 'lon': 80.2341, 'status': 'developed metro', 'fiber': 525, 'trench': 148, 'conn': 990, 'fixed': 32800},
    'Mylapore': {'lat': 13.0339, 'lon': 80.2696, 'status': 'developed metro', 'fiber': 523, 'trench': 147, 'conn': 988, 'fixed': 32700},
    'Nungambakkam': {'lat': 13.0541, 'lon': 80.2462, 'status': 'developed metro', 'fiber': 524, 'trench': 148, 'conn': 989, 'fixed': 32750},
    'Saidapet': {'lat': 13.0189, 'lon': 80.2208, 'status': 'developed metro', 'fiber': 519, 'trench': 143, 'conn': 976, 'fixed': 32550},
    'Chennai Central': {'lat': 13.0827, 'lon': 80.2707, 'status': 'developed metro', 'fiber': 520, 'trench': 143, 'conn': 975, 'fixed': 32500},
    'Chennai Egmore': {'lat': 13.0833, 'lon': 80.2686, 'status': 'developed metro', 'fiber': 520, 'trench': 143, 'conn': 975, 'fixed': 32500},
    'Mambalam': {'lat': 13.0386, 'lon': 80.2322, 'status': 'developed metro', 'fiber': 518, 'trench': 144, 'conn': 977, 'fixed': 32400},
    'Kodambakkam': {'lat': 13.0498, 'lon': 80.2339, 'status': 'developed metro', 'fiber': 519, 'trench': 144, 'conn': 978, 'fixed': 32450},
    'Chromepet': {'lat': 12.9516, 'lon': 80.1416, 'status': 'developed metro', 'fiber': 508, 'trench': 139, 'conn': 958, 'fixed': 31300},
    'Pallavaram': {'lat': 12.9685, 'lon': 80.1503, 'status': 'developed metro', 'fiber': 509, 'trench': 139, 'conn': 959, 'fixed': 31400},
    'Madhavaram': {'lat': 13.1350, 'lon': 80.2493, 'status': 'developed metro', 'fiber': 512, 'trench': 141, 'conn': 962, 'fixed': 31600},
    'Perambur': {'lat': 13.1106, 'lon': 80.2513, 'status': 'developed metro', 'fiber': 514, 'trench': 141, 'conn': 965, 'fixed': 31700},
    'Royapuram': {'lat': 13.1152, 'lon': 80.2923, 'status': 'developed metro', 'fiber': 518, 'trench': 144, 'conn': 980, 'fixed': 32000},
    'Thiruvottiyur': {'lat': 13.1587, 'lon': 80.2931, 'status': 'developed metro', 'fiber': 508, 'trench': 139, 'conn': 958, 'fixed': 31300},
    'Ennore': {'lat': 13.2213, 'lon': 80.3053, 'status': 'developed metro', 'fiber': 505, 'trench': 138, 'conn': 955, 'fixed': 31200},
    'Minjur': {'lat': 13.2542, 'lon': 80.2723, 'status': 'developed metro', 'fiber': 502, 'trench': 137, 'conn': 952, 'fixed': 31000},
    'Coimbatore': {'lat': 11.0168, 'lon': 76.9558, 'status': 'rapidly developing', 'fiber': 450, 'trench': 120, 'conn': 800, 'fixed': 27000},
    'Madurai': {'lat': 9.9252, 'lon': 78.1198, 'status': 'rapidly developing', 'fiber': 440, 'trench': 118, 'conn': 790, 'fixed': 26500},
    'Tiruchirappalli': {'lat': 10.7905, 'lon': 78.7047, 'status': 'rapidly developing', 'fiber': 435, 'trench': 115, 'conn': 785, 'fixed': 26000},
    'Vellore': {'lat': 12.9165, 'lon': 79.1325, 'status': 'rapidly developing', 'fiber': 425, 'trench': 113, 'conn': 775, 'fixed': 25800},
    'Salem': {'lat': 11.6643, 'lon': 78.1460, 'status': 'rapidly developing', 'fiber': 415, 'trench': 112, 'conn': 770, 'fixed': 25500},
    'Erode': {'lat': 11.3410, 'lon': 77.7172, 'status': 'rapidly developing', 'fiber': 412, 'trench': 111, 'conn': 768, 'fixed': 25300},
    'Tirunelveli': {'lat': 8.7139, 'lon': 77.7567, 'status': 'rapidly developing', 'fiber': 410, 'trench': 110, 'conn': 765, 'fixed': 25200},
    'Hosur': {'lat': 12.7409, 'lon': 77.8283, 'status': 'rapidly developing', 'fiber': 425, 'trench': 113, 'conn': 775, 'fixed': 25800},
    'Kancheepuram': {'lat': 12.8342, 'lon': 79.7036, 'status': 'rapidly developing', 'fiber': 430, 'trench': 114, 'conn': 778, 'fixed': 25900},
    'Tiruvallur': {'lat': 13.1267, 'lon': 79.9073, 'status': 'rapidly developing', 'fiber': 425, 'trench': 113, 'conn': 775, 'fixed': 25800},
    'Chengalpattu': {'lat': 12.6927, 'lon': 79.9707, 'status': 'rapidly developing', 'fiber': 394, 'trench': 108, 'conn': 738, 'fixed': 24609},
    'Ranipet': {'lat': 12.9317, 'lon': 79.3261, 'status': 'rapidly developing', 'fiber': 420, 'trench': 113, 'conn': 773, 'fixed': 25700},
    'Dindigul': {'lat': 10.3673, 'lon': 77.9803, 'status': 'rapidly developing', 'fiber': 411, 'trench': 110, 'conn': 765, 'fixed': 25100},
    'Thanjavur': {'lat': 10.7867, 'lon': 79.1378, 'status': 'rapidly developing', 'fiber': 409, 'trench': 109, 'conn': 763, 'fixed': 25050},
    'Thoothukudi': {'lat': 8.7642, 'lon': 78.1348, 'status': 'rapidly developing', 'fiber': 408, 'trench': 109, 'conn': 762, 'fixed': 25000},
    'Pollachi': {'lat': 10.6569, 'lon': 77.0054, 'status': 'rapidly developing', 'fiber': 415, 'trench': 112, 'conn': 770, 'fixed': 25500},
    'Poonamallee': {'lat': 13.0459, 'lon': 80.1134, 'status': 'rapidly developing', 'fiber': 440, 'trench': 118, 'conn': 790, 'fixed': 26500},
    'Maraimalai Nagar': {'lat': 12.7947, 'lon': 80.0053, 'status': 'rapidly developing', 'fiber': 430, 'trench': 114, 'conn': 778, 'fixed': 25900},
    'Sriperumbudur': {'lat': 12.9719, 'lon': 79.9442, 'status': 'rapidly developing', 'fiber': 425, 'trench': 113, 'conn': 775, 'fixed': 25800},
    'Oragadam': {'lat': 12.8194, 'lon': 79.9175, 'status': 'rapidly developing', 'fiber': 420, 'trench': 112, 'conn': 773, 'fixed': 25700},
    'Kanchipuram Town': {'lat': 12.8342, 'lon': 79.7036, 'status': 'rapidly developing', 'fiber': 428, 'trench': 114, 'conn': 777, 'fixed': 25850},
    'Ariyalur': {'lat': 11.1368, 'lon': 79.0786, 'status': 'developing', 'fiber': 413, 'trench': 114, 'conn': 775, 'fixed': 25824},
    'Cuddalore': {'lat': 11.7480, 'lon': 79.7714, 'status': 'developing', 'fiber': 407, 'trench': 109, 'conn': 761, 'fixed': 24950},
    'Karur': {'lat': 10.9601, 'lon': 78.0766, 'status': 'developing', 'fiber': 406, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Nagapattinam': {'lat': 10.7672, 'lon': 79.8449, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Namakkal': {'lat': 11.2189, 'lon': 78.1674, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Sivaganga': {'lat': 10.0271, 'lon': 78.4799, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Virudhunagar': {'lat': 9.5850, 'lon': 77.9624, 'status': 'developing', 'fiber': 406, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Tiruvarur': {'lat': 10.7713, 'lon': 79.6354, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Tiruvannamalai': {'lat': 12.2253, 'lon': 79.0747, 'status': 'developing', 'fiber': 408, 'trench': 109, 'conn': 762, 'fixed': 25000},
    'Krishnagiri': {'lat': 12.5186, 'lon': 78.2138, 'status': 'developing', 'fiber': 410, 'trench': 110, 'conn': 765, 'fixed': 25100},
    'Kanyakumari': {'lat': 8.0883, 'lon': 77.5385, 'status': 'developing', 'fiber': 403, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Pudukkottai': {'lat': 10.3833, 'lon': 78.8001, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Ramanathapuram': {'lat': 9.3638, 'lon': 78.8395, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Perambalur': {'lat': 11.2325, 'lon': 78.8806, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Theni': {'lat': 10.0104, 'lon': 77.4768, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Ooty': {'lat': 11.4102, 'lon': 76.6950, 'status': 'developing', 'fiber': 420, 'trench': 115, 'conn': 780, 'fixed': 26000},
    'Dharmapuri': {'lat': 12.1211, 'lon': 78.1582, 'status': 'developing', 'fiber': 406, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Villupuram': {'lat': 11.9401, 'lon': 79.4861, 'status': 'developing', 'fiber': 407, 'trench': 109, 'conn': 761, 'fixed': 24950},
    'Tirupathur': {'lat': 12.4953, 'lon': 78.5737, 'status': 'developing', 'fiber': 408, 'trench': 109, 'conn': 762, 'fixed': 25000},
    'Rasipuram': {'lat': 11.4676, 'lon': 78.2407, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Bhavani': {'lat': 11.4480, 'lon': 77.6826, 'status': 'developing', 'fiber': 410, 'trench': 110, 'conn': 765, 'fixed': 25100},
    'Mettupalayam': {'lat': 11.3100, 'lon': 76.9358, 'status': 'developing', 'fiber': 412, 'trench': 111, 'conn': 768, 'fixed': 25300},
    'Udumalpet': {'lat': 10.5850, 'lon': 77.2425, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Palani': {'lat': 10.4508, 'lon': 77.5219, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Kumbakonam': {'lat': 10.9703, 'lon': 79.3854, 'status': 'developing', 'fiber': 406, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Mayiladuthurai': {'lat': 11.1082, 'lon': 79.6528, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Sirkazhi': {'lat': 11.2362, 'lon': 79.7394, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Chidambaram': {'lat': 11.3983, 'lon': 79.6936, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Neyveli': {'lat': 11.5419, 'lon': 79.4808, 'status': 'developing', 'fiber': 407, 'trench': 109, 'conn': 761, 'fixed': 24950},
    'Tittakudi': {'lat': 11.3881, 'lon': 79.4828, 'status': 'developing', 'fiber': 404, 'trench': 107, 'conn': 758, 'fixed': 24800},
    'Manapparai': {'lat': 10.6031, 'lon': 78.4267, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Musiri': {'lat': 10.9369, 'lon': 78.4461, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Lalgudi': {'lat': 10.8758, 'lon': 78.8300, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Thuraiyur': {'lat': 11.1383, 'lon': 78.5925, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Arakkonam': {'lat': 13.0583, 'lon': 79.6639, 'status': 'developing', 'fiber': 410, 'trench': 110, 'conn': 765, 'fixed': 25100},
    'Sholinghur': {'lat': 12.9722, 'lon': 79.4269, 'status': 'developing', 'fiber': 408, 'trench': 109, 'conn': 762, 'fixed': 25000},
    'Tiruttani': {'lat': 13.1776, 'lon': 79.6408, 'status': 'developing', 'fiber': 409, 'trench': 109, 'conn': 763, 'fixed': 25050},
    'Kanchipuram': {'lat': 12.8342, 'lon': 79.7036, 'status': 'developing', 'fiber': 428, 'trench': 114, 'conn': 777, 'fixed': 25850},
    'Cheyyar': {'lat': 12.6453, 'lon': 79.5408, 'status': 'developing', 'fiber': 406, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Arni': {'lat': 12.6828, 'lon': 79.2831, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Polur': {'lat': 12.5225, 'lon': 79.1342, 'status': 'developing', 'fiber': 405, 'trench': 108, 'conn': 760, 'fixed': 24900},
    'Kalpakkam': {'lat': 12.5539, 'lon': 80.1586, 'status': 'developing', 'fiber': 410, 'trench': 110, 'conn': 765, 'fixed': 25100},
    'Mahabalipuram': {'lat': 12.6172, 'lon': 80.1928, 'status': 'developing', 'fiber': 412, 'trench': 111, 'conn': 768, 'fixed': 25300},
    'Puducherry Border': {'lat': 12.0259, 'lon': 79.8070, 'status': 'developing', 'fiber': 410, 'trench': 110, 'conn': 765, 'fixed': 25100},
}

# ============================================
# STYLING
# ============================================

def local_css():
    st.markdown("""
    <style>
        [data-testid="stSidebar"] {
            background-color: #f8fafc;
            border-right: 1px solid #e2e8f0;
            color: #0f172a !important;
        }
        [data-testid="stSidebar"] .stMarkdown,
        [data-testid="stSidebar"] .stButton > button,
        [data-testid="stSidebar"] .stCaption,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] .stNumberInput label,
        [data-testid="stSidebar"] .stChatMessage {
            color: #0f172a !important;
        }
        [data-testid="stSidebar"] .stButton > button {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 8px;
            padding: 8px 12px;
            text-align: left;
            transition: all 0.2s ease;
            font-size: 12px;
        }
        [data-testid="stSidebar"] .stButton > button:hover {
            background-color: #f1f5f9 !important;
            border-color: #8b5cf6 !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background-color: #dc2626 !important;
            color: white !important;
            border: none !important;
            text-align: center;
            font-weight: 600;
        }
        .stDownloadButton button {
            background-color: #E6E6FA !important;
            color: #4a4a4a !important;
            border: 1px solid #D8BFD8 !important;
            font-weight: 600;
        }
        [data-testid="stSidebar"] .stNumberInput input,
        [data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border: 1px solid #e2e8f0 !important;
        }
        [data-testid="stSidebar"] .stChatInput textarea {
            background-color: #ffffff !important;
            color: #0f172a !important;
        }
        .section-header {
            font-size: 10px;
            font-weight: 600;
            color: #64748b !important;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            margin-bottom: 10px;
            margin-top: 20px;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 5px;
        }
        .district-card {
            background: linear-gradient(135deg, #0ea5e9, #8b5cf6);
            color: white;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
        }
        .district-card h3 { margin: 0 0 10px 0; font-size: 18px; }
        .district-card p { margin: 2px 0; font-size: 12px; opacity: 0.9; }
        .metrics-row {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 8px;
            margin-bottom: 15px;
        }
        .metric-box {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 10px;
            text-align: center;
        }
        .metric-box .metric-value {
            font-size: 18px;
            font-weight: 700;
            color: #0f172a;
        }
        .metric-box .metric-label {
            font-size: 9px;
            color: #64748b;
            text-transform: uppercase;
            margin-top: 2px;
        }
        .folium-map { z-index: 0 !important; }
        .status-badge {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 10px;
            font-size: 10px;
            font-weight: 600;
        }
        .status-developed { background: #dcfce7; color: #166534; }
        .status-rapidly { background: #fef3c7; color: #92400e; }
        .status-developing { background: #e0e7ff; color: #3730a3; }

        /* Hide the JSON widget from st_folium returned_objects */
        div[data-testid="stJson"],
        section[data-testid="stJson"] {
            display: none !important;
        }
        .element-container .stJson,
        [data-testid="stVerticalBlock"] > [data-testid="stJson"],
        [data-testid="stMain"] > div > div > div > [data-testid="stJson"] {
            display: none !important;
        }

        /* Style the dataframe in sidebar */
        [data-testid="stSidebar"] [data-testid="stDataFrame"] {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
        }
        [data-testid="stSidebar"] [data-testid="stDataFrame"] table {
            font-size: 11px;
        }
        [data-testid="stSidebar"] [data-testid="stDataFrame"] th {
            background: #0f172a !important;
            color: white !important;
            font-size: 10px !important;
            text-transform: uppercase;
            padding: 8px 6px !important;
        }
        [data-testid="stSidebar"] [data-testid="stDataFrame"] td {
            padding: 6px !important;
            border-bottom: 1px solid #e2e8f0 !important;
            color: #0f172a !important;
        }
        [data-testid="stSidebar"] [data-testid="stDataFrame"] tr:hover td {
            background: #eef2ff !important;
        }

        /* Selected tower button highlight */
        [data-testid="stSidebar"] .stButton > button.selected-tower-btn {
            background-color: #fef2f2 !important;
            border-color: #dc2626 !important;
            color: #dc2626 !important;
            font-weight: 600;
        }
    </style>
    """, unsafe_allow_html=True)

# ============================================
# UTILITIES
# ============================================

def haversine(lat1, lon1, lat2, lon2):
    try:
        lat1, lon1, lat2, lon2 = float(lat1), float(lon1), float(lat2), float(lon2)
        R = 6371000
        phi1, phi2 = math.radians(lat1), math.radians(lat2)
        dphi = math.radians(lat2 - lat1)
        dlambda = math.radians(lon2 - lon1)
        a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
        return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    except:
        return 0

def format_num(n):
    return f"{n:,.0f}"

def format_distance(meters):
    if meters >= 1000:
        return f"{meters/1000:.2f} km"
    return f"{meters:.0f} m"

def get_status_class(status):
    if 'developed metro' in status.lower():
        return 'status-developed'
    elif 'rapidly' in status.lower():
        return 'status-rapidly'
    else:
        return 'status-developing'

# ============================================
# DISTRICT DETECTOR
# ============================================

class DistrictDetector:
    @staticmethod
    def find_district(lat, lon):
        min_dist = float('inf')
        best_name = None
        best_data = None

        for name, data in TAMIL_NADU_DISTRICTS.items():
            d = haversine(lat, lon, data['lat'], data['lon'])
            if d < min_dist:
                min_dist = d
                best_name = name
                best_data = data

        if best_name:
            return best_name, {
                'District': best_name,
                'LatCenter': best_data['lat'],
                'LonCenter': best_data['lon'],
                'Status': best_data['status'],
                'FiberCostPerM': best_data['fiber'],
                'TrenchingCostPerM': best_data['trench'],
                'ConnectorCost': best_data['conn'],
                'FixedCost': best_data['fixed']
            }

        return "Tamil Nadu", {
            'District': 'Tamil Nadu',
            'Status': 'developing',
            'FiberCostPerM': 400,
            'TrenchingCostPerM': 110,
            'ConnectorCost': 750,
            'FixedCost': 25000
        }

# ============================================
# TOWER GENERATOR (20km Radius)
# ============================================

class TowerGenerator:
    DIRECTIONS = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']

    @staticmethod
    def generate_towers(user_lat, user_lon, radius_km=20):
        random.seed(int(user_lat * 10000 + user_lon * 10000) % 1000000)

        count = random.randint(20, 45)
        towers = []

        for i in range(count):
            angle = random.uniform(0, 2 * math.pi)
            distance_m = random.uniform(500, radius_km * 1000)

            d_lat = (distance_m / 111320) * math.cos(angle)
            d_lon = (distance_m / (111320 * math.cos(math.radians(user_lat)))) * math.sin(angle)

            tower_lat = user_lat + d_lat
            tower_lon = user_lon + d_lon

            tower_id = random.randint(1000000000, 9999999999)

            towers.append({
                'id': tower_id,
                'name': f"Tower {tower_id}",
                'lat': round(tower_lat, 6),
                'lon': round(tower_lon, 6),
                'type': 'fiber'
            })

        towers.sort(key=lambda t: haversine(user_lat, user_lon, t['lat'], t['lon']))
        return towers

# ============================================
# ROUTING ENGINE
# ============================================

class RoutingEngine:
    @staticmethod
    def calculate_path(user_lat, user_lon, tower):
        try:
            t_lat = float(tower['lat'])
            t_lon = float(tower['lon'])

            dist = haversine(user_lat, user_lon, t_lat, t_lon)

            num_points = max(3, int(dist / 500))
            path = [(user_lat, user_lon)]

            for j in range(1, num_points):
                ratio = j / num_points
                offset_lat = random.uniform(-0.0005, 0.0005) * (dist / 1000)
                offset_lon = random.uniform(-0.0005, 0.0005) * (dist / 1000)

                p_lat = user_lat + (t_lat - user_lat) * ratio + offset_lat
                p_lon = user_lon + (t_lon - user_lon) * ratio + offset_lon
                path.append((p_lat, p_lon))

            path.append((t_lat, t_lon))

            conn_count = max(1, int(dist / 80))
            connectors = RoutingEngine.get_connectors_along_path(path, spacing_meters=80)

            return {
                'path': path,
                'distance': dist,
                'connectors': connectors,
                'connector_count': conn_count
            }
        except Exception as e:
            return None

    @staticmethod
    def get_connectors_along_path(path_coords, spacing_meters=80):
        if not path_coords or len(path_coords) < 2:
            return []

        connectors = []
        total_dist = 0
        segments = []

        for i in range(len(path_coords) - 1):
            d = haversine(path_coords[i][0], path_coords[i][1],
                         path_coords[i+1][0], path_coords[i+1][1])
            segments.append((path_coords[i], path_coords[i+1], d))
            total_dist += d

        num_connectors = int(total_dist / spacing_meters)
        if num_connectors == 0:
            return []

        step_dist = total_dist / (num_connectors + 1)
        current_target = step_dist
        current_accumulated = 0

        for start, end, seg_len in segments:
            if seg_len == 0:
                continue
            lat1, lon1 = start
            lat2, lon2 = end

            while current_accumulated + seg_len >= current_target:
                ratio = (current_target - current_accumulated) / seg_len
                conn_lat = lat1 + (lat2 - lat1) * ratio
                conn_lon = lon1 + (lon2 - lon1) * ratio
                connectors.append((conn_lat, conn_lon))
                current_target += step_dist
            current_accumulated += seg_len

        return connectors

# ============================================
# ANALYSIS
# ============================================

def analyze_all_routes(user_lat, user_lon, towers, cost_params):
    routes = []
    random.seed(int(user_lat * 10000 + user_lon * 10000) % 1000000)

    for tower in towers:
        routing = RoutingEngine.calculate_path(user_lat, user_lon, tower)
        if routing:
            dist = routing['distance']

            fiber_cost = dist * cost_params.get('FiberCostPerM', 400)
            trench_cost = dist * cost_params.get('TrenchingCostPerM', 110)
            conn_cost = routing['connector_count'] * cost_params.get('ConnectorCost', 750)
            fixed_cost = cost_params.get('FixedCost', 25000)
            total = fiber_cost + trench_cost + conn_cost + fixed_cost

            routes.append({
                'tower': tower,
                'distance': dist,
                'path': routing['path'],
                'connectors': routing['connectors'],
                'connector_count': routing['connector_count'],
                'total_cost': total,
                'breakdown': {
                    'fiber': fiber_cost,
                    'trench': trench_cost,
                    'conn': conn_cost,
                    'fixed': fixed_cost
                }
            })

    routes.sort(key=lambda x: x['distance'])
    return routes

# ============================================
# CHATBOT
# ============================================

def get_chatbot_response(query, context):
    q = query.lower()
    district = context.get('district', 'Unknown')
    costs = context.get('cost_params', {})
    routes = context.get('routes', [])
    selected = context.get('selected_route')

    if not costs:
        return "Please click on the map to analyze a location first."

    if any(k in q for k in ["best route", "shortest", "nearest", "optimal"]):
        if routes:
            r = routes[0]
            return f"**Best Route:** {r['tower']['name']}\n- Distance: {format_distance(r['distance'])}\n- Connectors: {r['connector_count']}\n- Cost: ₹{format_num(r['total_cost'])}"
        return "No routes yet."

    if any(k in q for k in ["all routes", "all towers", "show all"]):
        if routes:
            resp = f"**{len(routes)} Towers within 20km:**\n\n"
            for i, r in enumerate(routes[:10], 1):
                resp += f"{i}. {r['tower']['name'][:20]} - {format_distance(r['distance'])}, {r['connector_count']} conn\n"
            if len(routes) > 10:
                resp += f"...and {len(routes)-10} more"
            return resp
        return "No routes yet."

    if any(k in q for k in ["connector", "joint", "splice"]):
        if routes:
            total = sum(r['connector_count'] for r in routes)
            return f"**Total connectors across all routes:** {total}\n- Range: {routes[0]['connector_count']} to {routes[-1]['connector_count']}"
        return "No routes yet."

    if any(k in q for k in ["distance", "how far", "length"]):
        if routes:
            return f"**Distances:** Nearest: {format_distance(routes[0]['distance'])}, Farthest: {format_distance(routes[-1]['distance'])}"
        return "No routes yet."

    if any(k in q for k in ["breakdown", "cost", "price", "total"]):
        r = selected if selected else (routes[0] if routes else None)
        if r:
            bd = r['breakdown']
            return f"**Breakdown for {r['tower']['name'][:20]}:**\n- Fiber: ₹{format_num(bd['fiber'])}\n- Trenching: ₹{format_num(bd['trench'])}\n- Connectors ({r['connector_count']}): ₹{format_num(bd['conn'])}\n- Fixed: ₹{format_num(bd['fixed'])}\n**Total: ₹{format_num(r['total_cost'])}**"
        return "No route selected."

    if "fiber" in q:
        return f"**{district}** Fiber Cost: ₹{costs.get('FiberCostPerM', 'N/A')}/m"
    if "trench" in q or "dig" in q:
        return f"**{district}** Trenching: ₹{costs.get('TrenchingCostPerM', 'N/A')}/m"
    if "fixed" in q:
        return f"**{district}** Fixed Cost: ₹{format_num(costs.get('FixedCost', 0))}"

    if "compare" in q:
        if routes and len(routes) >= 2:
            return f"**Shortest:** {routes[0]['tower']['name'][:15]} - {format_distance(routes[0]['distance'])} - ₹{format_num(routes[0]['total_cost'])}\n**Longest:** {routes[-1]['tower']['name'][:15]} - {format_distance(routes[-1]['distance'])} - ₹{format_num(routes[-1]['total_cost'])}\n**Savings:** ₹{format_num(routes[-1]['total_cost'] - routes[0]['total_cost'])}"
        return "Need 2+ routes."

    if "hello" in q or "hi" in q:
        return f"Hello! Analyzing **{district}** area. Found {len(routes)} towers within 20km."
    if "help" in q:
        return "Try: 'best route', 'all towers', 'breakdown', 'compare', 'connectors', 'fiber cost'"

    if routes:
        return f"Found {len(routes)} towers near **{district}**. Ask 'best route' or 'all towers'."
    return "Click on the map to start analysis."

# ============================================
# MAIN APP
# ============================================

def main():
    st.set_page_config(page_title="CostraSphere TN", layout="wide", initial_sidebar_state="expanded")
    local_css()

    # State
    if 'user_pos' not in st.session_state:
        st.session_state.user_pos = {'lat': 13.0725, 'lon': 80.1018}
    if 'district_info' not in st.session_state:
        st.session_state.district_info = {"name": None, "params": {}}
    if 'towers' not in st.session_state:
        st.session_state.towers = []
    if 'routes' not in st.session_state:
        st.session_state.routes = []
    if 'selected_route' not in st.session_state:
        st.session_state.selected_route = None
    if 'show_all_paths' not in st.session_state:
        st.session_state.show_all_paths = True
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    def run_analysis(lat, lon, manual_district=None):
        try:
            if manual_district and manual_district != "Auto Detect":
                data = TAMIL_NADU_DISTRICTS.get(manual_district)
                if data:
                    dist_name = manual_district
                    dist_params = {
                        'District': manual_district,
                        'Status': data['status'],
                        'FiberCostPerM': data['fiber'],
                        'TrenchingCostPerM': data['trench'],
                        'ConnectorCost': data['conn'],
                        'FixedCost': data['fixed']
                    }
                else:
                    dist_name, dist_params = DistrictDetector.find_district(lat, lon)
            else:
                dist_name, dist_params = DistrictDetector.find_district(lat, lon)

            st.session_state.user_pos = {'lat': lat, 'lon': lon}
            st.session_state.district_info = {"name": dist_name, "params": dist_params}

            towers = TowerGenerator.generate_towers(lat, lon, SEARCH_RADIUS_KM)
            st.session_state.towers = towers

            routes = analyze_all_routes(lat, lon, towers, dist_params)
            st.session_state.routes = routes
            st.session_state.selected_route = routes[0] if routes else None

            return True
        except Exception as e:
            st.error(f"Error: {e}")
            return False

    # ==========================================
    # SIDEBAR
    # ==========================================
    with st.sidebar:
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
            <div style="width: 36px; height: 36px; background: linear-gradient(135deg, #0ea5e9, #8b5cf6); border-radius: 8px; display: flex; align-items: center; justify-content: center;">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2.5"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>
            </div>
            <div>
                <h1 style="font-size: 20px; font-weight: 700; margin: 0; line-height: 1; color: #0f172a;">CostraSphere</h1>
                <span style="font-size: 10px; color: #64748b; letter-spacing: 0.5px;">TAMIL NADU FTTP</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div class='section-header'>Location Input</div>", unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            u_lat = st.number_input("Latitude", value=st.session_state.user_pos['lat'], format="%.6f", label_visibility="collapsed")
        with col_b:
            u_lon = st.number_input("Longitude", value=st.session_state.user_pos['lon'], format="%.6f", label_visibility="collapsed")

        st.markdown("<div style='font-size:10px; color:#64748b; margin-top:5px;'>Override District:</div>", unsafe_allow_html=True)
        district_list = ["Auto Detect"] + sorted(TAMIL_NADU_DISTRICTS.keys())
        selected_city = st.selectbox("Select District", district_list, index=0, label_visibility="collapsed")

        st.markdown(f"<div style='font-size:10px; color:#64748b; margin:5px 0;'>Search Radius: <b>{SEARCH_RADIUS_KM} km</b></div>", unsafe_allow_html=True)

        if st.button("Analyze Network", type="primary", use_container_width=True):
            with st.spinner(f"Finding towers within {SEARCH_RADIUS_KM}km..."):
                run_analysis(u_lat, u_lon, selected_city)

        # District Profile
        if st.session_state.district_info["name"]:
            d_name = st.session_state.district_info["name"]
            d_params = st.session_state.district_info["params"]
            status = d_params.get('Status', 'developing')
            status_class = get_status_class(status)

            st.markdown("<div class='section-header'>Detected District</div>", unsafe_allow_html=True)
            st.markdown(f"""
            <div class="district-card">
                <h3>{d_name}</h3>
                <p><span class="status-badge {status_class}">{status}</span></p>
                <p><b>Fiber:</b> ₹{d_params.get('FiberCostPerM', 0)}/m</p>
                <p><b>Trenching:</b> ₹{d_params.get('TrenchingCostPerM', 0)}/m</p>
                <p><b>Connector:</b> ₹{d_params.get('ConnectorCost', 0)}/unit</p>
                <p><b>Fixed:</b> ₹{format_num(d_params.get('FixedCost', 0))}</p>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        # Metrics
        if st.session_state.routes:
            routes = st.session_state.routes
            total_conn = sum(r['connector_count'] for r in routes)
            avg_dist = sum(r['distance'] for r in routes) / len(routes)

            st.markdown("<div class='section-header'>Network Summary (20km Radius)</div>", unsafe_allow_html=True)
            st.markdown(f"""
            <div class="metrics-row">
                <div class="metric-box">
                    <div class="metric-value">{len(routes)}</div>
                    <div class="metric-label">Towers Found</div>
                </div>
                <div class="metric-box">
                    <div class="metric-value">{total_conn}</div>
                    <div class="metric-label">Total Connectors</div>
                </div>
                <div class="metric-box">
                    <div class="metric-value">{format_distance(avg_dist)}</div>
                    <div class="metric-label">Avg Distance</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Show All Paths Toggle
            show_all = st.checkbox("Show All Paths on Map", value=st.session_state.show_all_paths)
            st.session_state.show_all_paths = show_all

            # ==========================================
            # TOWER TABLE — using st.dataframe instead of raw HTML
            # ==========================================
            st.markdown(f"<div class='section-header'>All Towers ({len(routes)})</div>", unsafe_allow_html=True)

            selected_id = st.session_state.selected_route['tower']['id'] if st.session_state.selected_route else None

            # Build a clean pandas DataFrame
            df_rows = []
            for i, r in enumerate(routes, 1):
                is_sel = r['tower']['id'] == selected_id
                df_rows.append({
                    '#': i,
                    'Tower Name': r['tower']['name'],
                    'Distance': format_distance(r['distance']),
                    'Connectors': r['connector_count'],
                    'Cost (₹)': r['total_cost']
                })
            tower_df = pd.DataFrame(df_rows)

            # Display with column config for clean formatting
            st.dataframe(
                tower_df,
                column_config={
                    '#': st.column_config.NumberColumn(width='small'),
                    'Tower Name': st.column_config.TextColumn(width='medium'),
                    'Distance': st.column_config.TextColumn(width='small'),
                    'Connectors': st.column_config.NumberColumn(width='small'),
                    'Cost (₹)': st.column_config.NumberColumn(
                        width='medium',
                        format="₹ %d"
                    )
                },
                hide_index=True,
                height=280,
                use_container_width=True
            )

            # ==========================================
            # TOWER SELECTION — dropdown with tower names
            # ==========================================
            st.markdown("<div class='section-header'>Select Tower to Inspect</div>", unsafe_allow_html=True)

            # Build label list: "Tower Name — Distance"
            tower_options = {}
            for i, r in enumerate(routes):
                tower_options[f"{r['tower']['name']}  —  {format_distance(r['distance'])}"] = r

            # Find current selection label
            current_label = None
            if st.session_state.selected_route:
                for label, r in tower_options.items():
                    if r['tower']['id'] == st.session_state.selected_route['tower']['id']:
                        current_label = label
                        break

            selected_label = st.selectbox(
                "Choose Tower",
                options=list(tower_options.keys()),
                index=list(tower_options.keys()).index(current_label) if current_label else 0,
                label_visibility="collapsed"
            )

            if tower_options[selected_label]['tower']['id'] != (st.session_state.selected_route['tower']['id'] if st.session_state.selected_route else None):
                st.session_state.selected_route = tower_options[selected_label]
                st.rerun()

            # Quick-select buttons for first 6 towers
            st.markdown("<div style='font-size:9px; color:#64748b; margin:6px 0 4px;'>Quick Select:</div>", unsafe_allow_html=True)
            quick_cols = st.columns(3)
            for i, r in enumerate(routes[:6]):
                with quick_cols[i % 3]:
                    is_sel = st.session_state.selected_route and (st.session_state.selected_route['tower']['id'] == r['tower']['id'])
                    short_name = r['tower']['name'].replace("Tower ", "T")
                    btn_label = f"{'✓ ' if is_sel else ''}{short_name}"
                    if st.button(btn_label, key=f"tw_{r['tower']['id']}", use_container_width=True):
                        st.session_state.selected_route = r
                        st.rerun()

            if len(routes) > 6:
                st.caption(f"+ {len(routes) - 6} more — use dropdown above")

            # ==========================================
            # SELECTED ROUTE BREAKDOWN
            # ==========================================
            if st.session_state.selected_route:
                r = st.session_state.selected_route
                bd = r['breakdown']

                st.markdown("<div class='section-header'>Selected Route Details</div>", unsafe_allow_html=True)
                st.markdown(f"""
                <div style="background:#fff5f5; padding:12px; border:1px solid #fecaca; border-radius:8px; font-size:12px; color: #0f172a; margin-bottom:10px;">
                    <div style="font-weight:600; margin-bottom:8px; color:#dc2626;">{r['tower']['name']}</div>
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="color:#64748b;">Distance</span>
                        <span style="font-weight:600;">{format_distance(r['distance'])}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="color:#64748b;">Connectors</span>
                        <span style="font-weight:600;">{r['connector_count']}</span>
                    </div>
                    <hr style="margin:8px 0; border-color:#fecaca;">
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="color:#64748b;">Fiber Cable</span>
                        <span style="font-weight:600;">₹{format_num(bd['fiber'])}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="color:#64748b;">Trenching</span>
                        <span style="font-weight:600;">₹{format_num(bd['trench'])}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="color:#64748b;">Connectors ({r['connector_count']} × ₹{d_params.get('ConnectorCost', 0)})</span>
                        <span style="font-weight:600;">₹{format_num(bd['conn'])}</span>
                    </div>
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="color:#64748b;">Fixed Charges</span>
                        <span style="font-weight:600;">₹{format_num(bd['fixed'])}</span>
                    </div>
                    <hr style="margin:8px 0; border-color:#fecaca;">
                    <div style="display:flex; justify-content:space-between;">
                        <span style="font-weight:700;">TOTAL</span>
                        <span style="font-weight:700; color:#16a34a; font-size:14px;">₹{format_num(r['total_cost'])}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Download Report
                city_status = d_params.get('Status', 'developing')
                report_html = f"""
                <html><body style="font-family: 'Segoe UI', sans-serif; padding:30px; color:#333;">
                <div style="text-align:center; border-bottom:2px solid #0ea5e9; padding-bottom:20px; margin-bottom:20px;">
                    <h1 style="color:#0f172a; margin:0;">CostraSphere Network Report</h1>
                    <p style="color:#64748b; font-size:12px;">Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    <p style="color:#0ea5e9; font-size:14px;">{d_name} | Search Radius: {SEARCH_RADIUS_KM}km | {len(routes)} Towers Found</p>
                </div>
                <h3 style="color:#0ea5e9;">All Towers Within {SEARCH_RADIUS_KM}km</h3>
                <table style="width:100%; border-collapse:collapse; margin-bottom:20px;">
                    <thead><tr style="background:#0f172a; color:white;"><th style="padding:8px; text-align:left;">#</th><th style="padding:8px; text-align:left;">Tower ID</th><th style="padding:8px; text-align:right;">Distance</th><th style="padding:8px; text-align:right;">Connectors</th><th style="padding:8px; text-align:right;">Cost (INR)</th></tr></thead>
                    <tbody>
                """
                for idx, rt in enumerate(routes, 1):
                    bg = "#fff5f5" if rt['tower']['id'] == r['tower']['id'] else ""
                    style = f'style="background:{bg};"' if bg else ""
                    report_html += f"""
                        <tr {style}><td style="padding:6px; border:1px solid #e2e8f0;">{idx}</td><td style="padding:6px; border:1px solid #e2e8f0;">{rt['tower']['name']}</td><td style="padding:6px; border:1px solid #e2e8f0; text-align:right;">{format_distance(rt['distance'])}</td><td style="padding:6px; border:1px solid #e2e8f0; text-align:right;">{rt['connector_count']}</td><td style="padding:6px; border:1px solid #e2e8f0; text-align:right;">₹{format_num(rt['total_cost'])}</td></tr>
                    """
                report_html += f"""
                    </tbody>
                </table>
                <h3 style="color:#0ea5e9;">Selected Route: {r['tower']['name']}</h3>
                <p><b>Distance:</b> {format_distance(r['distance'])} | <b>Connectors:</b> {r['connector_count']}</p>
                <p><b>Cost Breakdown:</b></p>
                <ul>
                    <li>Fiber: ₹{format_num(bd['fiber'])}</li>
                    <li>Trenching: ₹{format_num(bd['trench'])}</li>
                    <li>Connectors: ₹{format_num(bd['conn'])}</li>
                    <li>Fixed: ₹{format_num(bd['fixed'])}</li>
                </ul>
                <p style="font-size:18px; font-weight:bold; color:#16a34a;">Total: ₹{format_num(r['total_cost'])}</p>
                <p style="color:#64748b; font-size:12px; margin-top:20px;">District: {d_name} ({city_status})</p>
                </body></html>
                """
                st.download_button("Download Full Report", report_html, f"report_{d_name.replace(' ', '_')}.html", use_container_width=True)

        # Chatbot
        st.divider()
        st.markdown("<div class='section-header'>Network Assistant</div>", unsafe_allow_html=True)

        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if prompt := st.chat_input("Ask about routes, costs..."):
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            context = {
                "district": st.session_state.district_info.get("name"),
                "cost_params": st.session_state.district_info.get("params"),
                "routes": st.session_state.routes,
                "selected_route": st.session_state.selected_route
            }
            response = get_chatbot_response(prompt, context)

            st.session_state.chat_history.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.markdown(response)

    # ==========================================
    # MAP
    # ==========================================
    view_center = [st.session_state.user_pos['lat'], st.session_state.user_pos['lon']]
    m = folium.Map(location=view_center, zoom_start=13, tiles="CartoDB positron")

    # 20km Radius Circle
    if st.session_state.towers:
        folium.Circle(
            view_center,
            radius=SEARCH_RADIUS_KM * 1000,
            color=COLOR_RADIUS,
            fill=False,
            weight=2,
            dash_array='10, 10',
            opacity=0.7,
            popup=f"Search Radius: {SEARCH_RADIUS_KM}km"
        ).add_to(m)

    # User Location
    folium.CircleMarker(
        view_center,
        radius=12, color=COLOR_USER, fill=True, fill_color=COLOR_USER, fill_opacity=0.9,
        popup="<b>Your Location</b>"
    ).add_to(m)

    # All Towers and Paths
    if st.session_state.routes and st.session_state.show_all_paths:
        selected_id = st.session_state.selected_route['tower']['id'] if st.session_state.selected_route else None

        for r in st.session_state.routes:
            is_sel = r['tower']['id'] == selected_id

            if not is_sel:
                folium.PolyLine(
                    r['path'], color=COLOR_PATH_OTHER, weight=1.5, opacity=0.4
                ).add_to(m)
                for c in r['connectors']:
                    folium.CircleMarker([c[0], c[1]], radius=1.5, color=COLOR_CONNECTOR_OTHER, fill=True, fill_opacity=0.5).add_to(m)

    # Tower Markers
    for r in st.session_state.routes:
        t = r['tower']
        is_sel = st.session_state.selected_route and (st.session_state.selected_route['tower']['id'] == t['id'])

        popup_html = f"""
        <div style="font-size:12px;">
            <b>{t['name']}</b><br>
            Distance: <b>{format_distance(r['distance'])}</b><br>
            Connectors: <b>{r['connector_count']}</b><br>
            Cost: <b>₹{format_num(r['total_cost'])}</b>
        </div>
        """

        color = COLOR_TOWER_SELECTED if is_sel else COLOR_TOWER
        radius = 8 if is_sel else 4
        opacity = 1 if is_sel else 0.7

        folium.CircleMarker(
            [t['lat'], t['lon']], radius=radius, color=color, fill=True, fill_color=color, fill_opacity=opacity,
            popup=folium.Popup(popup_html, max_width=200)
        ).add_to(m)

    # Selected Route
    if st.session_state.selected_route:
        r = st.session_state.selected_route
        folium.PolyLine(r['path'], color=COLOR_PATH, weight=4, opacity=0.9).add_to(m)
        for c in r['connectors']:
            folium.CircleMarker([c[0], c[1]], radius=2.5, color=COLOR_CONNECTOR, fill=True, fill_opacity=1).add_to(m)

        m.fit_bounds([[r['tower']['lat'], r['tower']['lon']], view_center])

    out = st_folium(m, width="100%", height=800, returned_objects=["last_clicked"])

    # Handle Click
    if out and out.get("last_clicked"):
        clicked_lat = out["last_clicked"]["lat"]
        clicked_lon = out["last_clicked"]["lng"]

        if abs(clicked_lat - st.session_state.user_pos['lat']) > 0.001 or abs(clicked_lon - st.session_state.user_pos['lon']) > 0.001:
            if run_analysis(clicked_lat, clicked_lon):
                st.rerun()

if __name__ == "__main__":
    main()