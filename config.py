"""
Configuration File
Centralized configuration for the Weather Prediction Project
"""

# API Configuration
API_KEY = "ff60413df19ad10280dec583b53f558a"
BASE_URL = "https://api.openweathermap.org/data/2.5"

# Location Configuration
DEFAULT_CITY = "Kathmandu"
DEFAULT_COUNTRY_CODE = "NP"

# Nepal Cities
CITIES = {
    "kathmandu": {"city": "Kathmandu", "country_code": "NP"},
    "pokhara": {"city": "Pokhara", "country_code": "NP"},
    "lalitpur": {"city": "Lalitpur", "country_code": "NP"},
    "biratnagar": {"city": "Biratnagar", "country_code": "NP"},
    "bharatpur": {"city": "Bharatpur", "country_code": "NP"},
    "birgunj": {"city": "Birgunj", "country_code": "NP"},
    "dharan": {"city": "Dharan", "country_code": "NP"},
    "hetauda": {"city": "Hetauda", "country_code": "NP"},
}

# Data Configuration
FORECAST_DAYS = 7
DATA_DIR = "data"
MODELS_DIR = "models"
VISUALIZATIONS_DIR = "visualizations"
LOGS_DIR = "logs"

# File Paths
RAW_DATA_FILE = f"{DATA_DIR}/weather_raw.json"
PROCESSED_DATA_FILE = f"{DATA_DIR}/weather_data.csv"

# Model Configuration
RANDOM_FOREST_PARAMS = {
    "n_estimators": 100,
    "max_depth": 10,
    "random_state": 42,
    "n_jobs": -1
}

GRADIENT_BOOSTING_PARAMS = {
    "n_estimators": 100,
    "learning_rate": 0.1,
    "max_depth": 5,
    "random_state": 42
}

# Feature Configuration
FEATURE_COLUMNS = [
    'temp_min', 'temp_max', 'pressure', 'humidity',
    'wind_speed', 'cloudiness', 'visibility',
    'weather_code', 'month', 'day'
]

TARGET_COLUMN = 'temperature'

# Visualization Configuration
PLOT_STYLE = 'whitegrid'
FIGURE_SIZE = (12, 6)
DPI = 300

# Test/Train Split
TEST_SIZE = 0.2
RANDOM_STATE = 42
