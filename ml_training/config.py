# ml_training/config.py
from pathlib import Path

# Base directory of the training script
BASE_DIR = Path(__file__).parent.absolute()

# Path to the data file
DATA_PATH = BASE_DIR / 'chhattisgarh_rockfall_combined.csv'

# Path where the final trained model will be saved for the backend to use
MODEL_OUTPUT_PATH = BASE_DIR.parent / 'backend/ml_models/rockfall_model.joblib'

# The name of the column we are trying to predict
TARGET_COLUMN = 'Rockfall_occurred'

# Feature configuration (from your file, for data_processing.py to use)
NUMERICAL_FEATURES = [
    'Rainfall_mm_last_24h', 'Vibration_mm_s', 'Vibration_g',
    'Slope_before_deg', 'Slope_after_deg', 'Crack_length_before_m',
    'Crack_length_after_m', 'Crack_width_before_cm', 'Crack_width_after_cm',
    'Groundwater_level_m', 'Temperature_C', 'Humidity_%', 'Wind_speed_m_s',
    'Latitude', 'Longitude'
]

CATEGORICAL_FEATURES = [
    'Rainfall_Category', 'Blasting_activity', 'Weather_conditions', 'Rock_type'
]

# Model configuration (for model.py to use)
MODEL_CONFIG = {
    'random_state': 42,
    'n_estimators': 200,
    'max_depth': None,
    'class_weight': 'balanced',
    'n_jobs': -1
}