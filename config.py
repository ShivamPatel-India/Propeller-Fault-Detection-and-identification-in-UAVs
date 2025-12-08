"""
Configuration file for UAV Fault Detection Project
Author: Shivam
Institution: Cal Poly Pomona

This file contains all configuration settings including:
- Data paths
- Model hyperparameters
- Training settings
- Evaluation metrics
"""

import os
import torch
from pathlib import Path

# ============================================================================
# DATA PATHS
# ============================================================================

# Base paths to PADRE dataset
BEBOP_DATA_PATH = r"C:\CS-6950\UAV_Fault_Detection\data\Parrot_Bebop_2"
SOLO_DATA_PATH = r"C:\CS-6950\UAV_Fault_Detection\data\3DR_Solo"

# Convert to Path objects for new scripts
DATA_ROOT = Path(r"C:\CS-6950\UAV_Fault_Detection\data")
BEBOP_DATA_PATH_OBJ = Path(BEBOP_DATA_PATH)
SOLO_DATA_PATH_OBJ = Path(SOLO_DATA_PATH)

# Data type folders
DATA_FOLDERS = {
    'dwt': 'DWT_data',
    'fft': 'FFT_data',
    'raw': 'Raw_data',
    'normalized': 'Normalized_data',
    'range': 'Range_data',
    'emd': 'EMD_data',
    'hht': 'HHT_data'  # Only for Solo
}

# Output directories
RESULTS_DIR = r"C:\CS-6950\UAV_Fault_Detection\results"
MODELS_DIR = os.path.join(RESULTS_DIR, "models")
PLOTS_DIR = os.path.join(RESULTS_DIR, "plots")
METRICS_DIR = os.path.join(RESULTS_DIR, "metrics")

# Create output directories if they don't exist
for dir_path in [RESULTS_DIR, MODELS_DIR, PLOTS_DIR, METRICS_DIR]:
    os.makedirs(dir_path, exist_ok=True)

# ============================================================================
# FAULT CLASS MAPPINGS
# ============================================================================

# Parrot Bebop 2 - 20 fault classes
BEBOP_FAULT_CLASSES = {
    '0000': 0,   # All healthy
    '0001': 1,   # A chipped
    '0010': 2,   # A bent tip
    '0100': 3,   # B chipped
    '0200': 4,   # B bent tip
    '1000': 5,   # D chipped
    '2000': 6,   # D bent tip
    '0020': 7,   # C bent tip
    '0002': 8,   # D bent tip (alternative)
    '1100': 9,   # A,B chipped
    '1020': 10,  # A chipped, C bent
    '1002': 11,  # A,D chipped
    '0120': 12,  # B chipped, C bent
    '0102': 13,  # B,D chipped
    '0022': 14,  # C,D bent
    '1120': 15,  # A,B chipped, C bent
    '1102': 16,  # A,B,D chipped
    '1022': 17,  # A chipped, C,D bent
    '0122': 18,  # B chipped, C,D bent
    '1122': 19   # All faulty
}

# 3DR Solo - 9 fault classes
SOLO_FAULT_CLASSES = {
    '0000': 0,   # All healthy
    '0001': 1,   # A has 1cm loss
    '0010': 2,   # A has 2cm loss
    '0200': 3,   # B has 2cm loss
    '2000': 4,   # D has 2cm loss
    '2010': 5,   # D 2cm, A 2cm
    '2001': 6,   # D 2cm, A 1cm
    '0210': 7,   # B 2cm, A 2cm
    '0201': 8    # B 2cm, A 1cm
}

NUM_CLASSES_BEBOP = 20
NUM_CLASSES_SOLO = 9

# ============================================================================
# MODEL HYPERPARAMETERS
# ============================================================================

# Neural Network Architecture
HIDDEN_NEURONS = [64, 128, 196]  # Will try different configurations
DROPOUT_RATE = 0.5
L2_REGULARIZATION = 0.01

# Activation functions
HIDDEN_ACTIVATION = 'relu'
OUTPUT_ACTIVATION = 'softmax'

# Convolutional Network (Conv1D)
CONV_FILTERS = [2, 3, 5, 10]
CONV_KERNEL_SIZES = [4, 8, 16, 32, 64, 128, 256, 360]

# ============================================================================
# TRAINING SETTINGS
# ============================================================================

# Data split ratios
TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

# Training hyperparameters
BATCH_SIZE = 512  # Can be adjusted: 512, 1024, 2048
LEARNING_RATE = 0.001
MAX_EPOCHS = 100
EARLY_STOPPING_PATIENCE = 50  # Stop if no improvement for 50 epochs

# Optimizer
OPTIMIZER = 'rmsprop'  # As per papers

# Loss function
LOSS_FUNCTION = 'cross_entropy'

# Device configuration
DEVICE = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Random seed for reproducibility
RANDOM_SEED = 42

# ============================================================================
# EVALUATION METRICS
# ============================================================================

# QAC (Accurate Classification Quality)
QAC_ALPHA = 3.0  # As per papers

# QACT (Classification-Time Quality)
QACT_T0 = 1.0  # T0 = 1ms reference time
REAL_TIME_THRESHOLD = 2.0  # Processing must be < 2ms for real-time

# ============================================================================
# DATA PREPROCESSING
# ============================================================================

# Window sizes for different data types
WINDOW_SIZES = {
    'dwt': [8, 16, 32, 64],
    'fft': [16, 32, 64, 128, 256],
    'raw': [2, 4, 8, 16, 32],
    'normalized': [8, 16, 32, 64]
}

# Normalization ranges
NORM_RANGE = (-1, 1)

# ============================================================================
# LOGGING AND CHECKPOINTING
# ============================================================================

# Checkpoint settings
SAVE_BEST_MODEL = True
CHECKPOINT_FREQUENCY = 10  # Save every N epochs

# Logging
LOG_INTERVAL = 10  # Log every N batches
VERBOSE = True

# ============================================================================
# MODEL-SPECIFIC CONFIGURATIONS
# ============================================================================

# These will be populated when building specific models
MODEL_CONFIGS = {
    'B-DWT-A-16-20': {
        'drone': 'bebop',
        'data_type': 'dwt',
        'sensors': ['accelerometer'],
        'window_size': 16,
        'num_classes': 20,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 264,
        'architecture': 'feedforward',
        'hidden_layers': [128, 64],
        'dropout': 0.3
    },
    'B-DWT-AG-16-20': {
        'drone': 'bebop',
        'data_type': 'dwt',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 16,
        'num_classes': 20,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 528,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3
    },
    
    # ========================================================================
    # BEBOP FFT MODELS (Updated with fft_folder parameter)
    # ========================================================================
    'B-FFT-AG-128-20': {
        'drone': 'bebop',
        'data_type': 'fft',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 128,
        'num_classes': 20,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3,
        'window_type': 'Hann',
        # FFT-specific parameters (REQUIRED by fft_dataset.py):
        'fft_folder': '128_Hann_20_52',  # Primary folder - 33 bins
        'accel_range': '16g',
        'gyro_range': '1000dps',
        'use_gyro': True,
        'freq_bins': (20, 52),
        'n_bins': 33
    },
    
    # Alternative: Different FFT folder
    'B-FFT-AG-128-16': {
        'drone': 'bebop',
        'data_type': 'fft',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 128,
        'num_classes': 20,
        'hidden_neurons': 100,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3,
        'window_type': 'Hann',
        'fft_folder': '128_Hann_16_36',  # Alternative folder - 21 bins
        'accel_range': '16g',
        'gyro_range': '1000dps',
        'use_gyro': True,
        'freq_bins': (16, 36),
        'n_bins': 21
    },
    
    # Alternative: Accelerometer only
    'B-FFT-A-128-20': {
        'drone': 'bebop',
        'data_type': 'fft',
        'sensors': ['accelerometer'],
        'window_size': 128,
        'num_classes': 20,
        'hidden_neurons': 100,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [128, 64],
        'dropout': 0.3,
        'window_type': 'Hann',
        'fft_folder': '128_Hann_20_52',
        'accel_range': '16g',
        'gyro_range': None,
        'use_gyro': False,
        'freq_bins': (20, 52),
        'n_bins': 33
    },
    
    'B-FFT-AG-256-20': {
        'drone': 'bebop',
        'data_type': 'fft',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 256,
        'num_classes': 20,
        'hidden_neurons': 128,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3,
        'fft_folder': '256_Hann_40_104',
        'accel_range': '16g',
        'gyro_range': '1000dps',
        'use_gyro': True,
        'freq_bins': (40, 104),
        'n_bins': 65
    },
    # ========================================================================
    # BEBOP OTHER MODELS
    # ========================================================================
    'B-RAW-AG-8-20': {
        'drone': 'bebop',
        'data_type': 'raw',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 8,
        'num_classes': 20,
        'hidden_neurons': 128,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3
    },
    'B-NORM-AG-32-20': {
        'drone': 'bebop',
        'data_type': 'normalized',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 32,
        'num_classes': 20,
        'hidden_neurons': 128,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3
    },
    
    # ========================================================================
    # SOLO MODELS
    # ========================================================================
    'S-DWT-A-64-9': {
        'drone': 'solo',
        'data_type': 'dwt',
        'sensors': ['accelerometer'],
        'window_size': 64,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 840,  # FIXED: Was 528, actual is 840
        'architecture': 'feedforward',
        'hidden_layers': [128, 64],
        'dropout': 0.3,
        'description': 'Solo DWT Accelerometer only - window 64'
    },
    
    'S-DWT-AG-64-16-9': {
        'drone': 'solo',
        'data_type': 'dwt',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': {'accelerometer': 64, 'gyroscope': 16},
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 1104,  # FIXED: Was 792, actual is 840 + 264 = 1104
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3,
        'description': 'Solo DWT Accel(64) + Gyro(16) - mixed windows'
    },

    'S-DWT-G-16-9': {
        'drone': 'solo',
        'data_type': 'dwt',
        'sensors': ['gyroscope'],
        'window_size': 16,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 264,
        'architecture': 'feedforward',
        'hidden_layers': [128, 64],
        'dropout': 0.3,
        'description': 'Solo DWT Gyroscope only - window 16'
    },

    'S-DWT-AG-16-9': {
        'drone': 'solo',
        'data_type': 'dwt',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 16,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'disabled',  # DISABLED: No ACCEL window 16 data available
        'input_dim': 528,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3,
        'description': 'Solo DWT Accelerometer + Gyroscope - window 16 (NO DATA AVAILABLE)'
    },

    'S-FFT-AG-64-9': {
        'drone': 'solo',
        'data_type': 'fft',
        'sensors': ['accelerometer', 'gyroscope', 'barometer'],
        'window_size': 64,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3,
        'window_type': 'Hann',
        # FFT-specific parameters:
        'fft_folder': '64_Hann_1_33',  # Solo combined file
        'accel_range': '16g',
        'gyro_range': '2kdps',
        'use_gyro': True,
        'freq_bins': (1, 33),
        'n_bins': 33
    },
    
    'S-NORM-AG-32-9': {
        'drone': 'solo',
        'data_type': 'normalized',
        'sensors': ['accelerometer', 'gyroscope', 'barometer'],
        'window_size': 32,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3
    },
    
    # ========================================================================
    # SOLO EMD MODELS (Empirical Mode Decomposition)
    # ========================================================================
    'S-EMD-A-16-9': {
        'drone': 'solo',
        'data_type': 'emd',
        'sensors': ['accelerometer'],  # ACCEL folder
        'window_size': 16,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 960,  # 12 channels × 5 IMF × 16 samples = 960
        'architecture': 'feedforward',
        'hidden_layers': [512, 256, 128],  # Larger layers for high dimensionality
        'dropout': 0.3,
        'description': 'EMD Accelerometer - 98.61% expected (from papers)'
    },
    
    'S-EMD-G-16-9': {
        'drone': 'solo',
        'data_type': 'emd',
        'sensors': ['gyroscope'],  # GYRO folder
        'window_size': 16,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'critical',
        'input_dim': 960,  # 12 channels × 5 IMF × 16 samples = 960
        'architecture': 'feedforward',
        'hidden_layers': [512, 256, 128],  # Larger layers for high dimensionality
        'dropout': 0.3,
        'description': 'EMD Gyroscope - 97.74% expected (from papers)'
    },
    
    'S-RAW-AG-8-9': {
        'drone': 'solo',
        'data_type': 'raw',
        'sensors': ['accelerometer', 'gyroscope'],
        'window_size': 8,
        'num_classes': 9,
        'hidden_neurons': 128,
        'priority': 'medium',
        'input_dim': None,
        'architecture': 'feedforward',
        'hidden_layers': [256, 128, 64],
        'dropout': 0.3
    }
}


# Drone configuration mapping
DRONE_CONFIG = {
    'bebop': {
        'name': 'Parrot_Bebop_2',
        'data_path': BEBOP_DATA_PATH_OBJ,
        'num_classes': NUM_CLASSES_BEBOP,
        'fault_codes': BEBOP_FAULT_CLASSES,  # Dictionary for EMD loader
        'fault_codes_list': list(BEBOP_FAULT_CLASSES.keys()),  # List for DWT loader
        'sensor_ranges': {
            'accelerometer': '16g',
            'gyroscope': '1kdps'
        }
    },
    'solo': {
        'name': '3DR_Solo',
        'data_path': SOLO_DATA_PATH_OBJ,
        'num_classes': NUM_CLASSES_SOLO,
        'fault_codes': SOLO_FAULT_CLASSES,  # Dictionary for EMD loader
        'fault_codes_list': list(SOLO_FAULT_CLASSES.keys()),  # List for DWT loader
        'sensor_ranges': {
            'accelerometer': '16g',
            'gyroscope': '2kdps'
        }
    }
}

# Training configuration mapping
TRAINING_CONFIG = {
    'batch_size': BATCH_SIZE,
    'epochs': MAX_EPOCHS,
    'learning_rate': LEARNING_RATE,
    'weight_decay': L2_REGULARIZATION,
    'optimizer': OPTIMIZER.title(),
    'loss_function': 'CrossEntropyLoss',
    'scheduler': 'ReduceLROnPlateau',
    'scheduler_patience': 10,
    'scheduler_factor': 0.5,
    'early_stopping': True,
    'early_stopping_patience': EARLY_STOPPING_PATIENCE,
    'early_stopping_delta': 0.001,
    'train_split': TRAIN_RATIO,
    'val_split': VAL_RATIO,
    'test_split': TEST_RATIO,
    'random_seed': RANDOM_SEED,
    'device': str(DEVICE),
    'num_workers': 0,  # Set to 0 for Windows
    'pin_memory': False
}

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def get_data_path(uav, data_type):
    """Get the full path to a specific data folder."""
    base_path = BEBOP_DATA_PATH if uav.lower() == 'bebop' else SOLO_DATA_PATH
    folder = DATA_FOLDERS.get(data_type.lower(), '')
    return os.path.join(base_path, folder)

def get_fault_class_mapping(uav):
    """Get fault class mapping for a specific UAV."""
    return BEBOP_FAULT_CLASSES if uav.lower() == 'bebop' else SOLO_FAULT_CLASSES

def get_num_classes(uav):
    """Get number of classes for a specific UAV."""
    return NUM_CLASSES_BEBOP if uav.lower() == 'bebop' else NUM_CLASSES_SOLO

def get_model_config(model_name):
    """Get configuration for a specific model."""
    return MODEL_CONFIGS.get(model_name)

def get_critical_models():
    """Get list of critical priority models."""
    return [name for name, config in MODEL_CONFIGS.items() 
            if config.get('priority') == 'critical']

def get_model_save_path(model_name, epoch=None):
    """Generate save path for model."""
    if epoch is not None:
        return os.path.join(MODELS_DIR, f"{model_name}_epoch_{epoch}.pth")
    return os.path.join(MODELS_DIR, f"{model_name}_best.pth")

# Alias for compatibility
MODELS_TO_BUILD = MODEL_CONFIGS

def print_config():
    """Print current configuration."""
    print("=" * 70)
    print("UAV FAULT DETECTION - CONFIGURATION")
    print("=" * 70)
    print(f"Bebop Data Path: {BEBOP_DATA_PATH}")
    print(f"Solo Data Path: {SOLO_DATA_PATH}")
    print(f"Results Directory: {RESULTS_DIR}")
    print(f"Device: {DEVICE}")
    print(f"Bebop Classes: {NUM_CLASSES_BEBOP}")
    print(f"Solo Classes: {NUM_CLASSES_SOLO}")
    print(f"Batch Size: {BATCH_SIZE}")
    print(f"Max Epochs: {MAX_EPOCHS}")
    print(f"Hidden Neurons: {HIDDEN_NEURONS}")
    print(f"Total Models: {len(MODEL_CONFIGS)}")
    print("=" * 70)

if __name__ == "__main__":
    print_config()