"""
FFT Data Loader for UAV Fault Detection
Flexible loader that works with any FFT folder configuration
Supports both Bebop (separate files) and Solo (combined files)

Author: Shivam
Course: CS-6950, Cal Poly Pomona
"""

import os
import glob
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import torch
from torch.utils.data import Dataset, DataLoader
import config


class FFTDataset(Dataset):
    """PyTorch Dataset for FFT preprocessed sensor data"""
    
    def __init__(self, features, labels):
        """
        Args:
            features: numpy array of shape (n_samples, n_features)
            labels: numpy array of shape (n_samples,)
        """
        self.features = torch.FloatTensor(features)
        self.labels = torch.LongTensor(labels)
    
    def __len__(self):
        return len(self.labels)
    
    def __getitem__(self, idx):
        return self.features[idx], self.labels[idx]


def parse_fft_filename(filename):
    """
    Extract fault code from FFT filename
    
    Examples:
    - Bebop: Bebop2_16g_FFT_ACCEL_128_Hann_20_52_0000.csv → '0000'
    - Solo: Solo_FFT_ACCEL_XYZ_GYRO_XYZ_BAR_16g_2kdps_16bit_128_Hann_1_65_0000.csv → '0000'
    
    Returns:
        fault_code (str): 4-digit fault code
    """
    parts = filename.replace('.csv', '').split('_')
    fault_code = parts[-1]  # Last part is always fault code
    return fault_code


def extract_frequency_band(fft_data, start_bin, end_bin, window_size):
    """
    Extract specific frequency band from FFT data
    
    Args:
        fft_data: numpy array of shape (n_samples, n_columns)
        start_bin: Starting bin number (e.g., 20)
        end_bin: Ending bin number (e.g., 52)
        window_size: FFT window size (e.g., 128)
        
    Returns:
        extracted_features: numpy array with only selected frequency bins
    """
    # Calculate number of bins per axis
    n_columns = fft_data.shape[1]
    total_bins = end_bin - start_bin + 1  # e.g., 52-20+1 = 33 bins
    
    # Determine number of axes based on column count
    # For 128_Hann_20_52: 33 bins per axis
    n_axes = n_columns // total_bins
    
    # Bins are organized sequentially: [axis1_bins, axis2_bins, ...]
    # We keep all bins as they're already filtered to the desired range
    return fft_data


def load_fft_single_file(filepath):
    """
    Load a single FFT CSV file
    
    Args:
        filepath: Path to CSV file
        
    Returns:
        features: numpy array of FFT magnitudes
    """
    try:
        df = pd.read_csv(filepath, header=None)
        return df.values
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return None


def detect_drone_type(data_path):
    """
    Auto-detect drone type from path or files
    
    Args:
        data_path: Path to data directory
        
    Returns:
        drone_type: 'Bebop' or 'Solo'
        expected_classes: 20 for Bebop, 9 for Solo
    """
    data_path = str(data_path).lower()
    
    if 'bebop' in data_path or 'parrot' in data_path:
        return 'Bebop', 20
    elif 'solo' in data_path or '3dr' in data_path:
        return 'Solo', 9
    else:
        # Try to detect from files
        sample_files = glob.glob(os.path.join(data_path, '*.csv'))
        if sample_files:
            if 'Bebop' in sample_files[0]:
                return 'Bebop', 20
            elif 'Solo' in sample_files[0]:
                return 'Solo', 9
    
    raise ValueError(f"Cannot determine drone type from path: {data_path}")


def load_fft_multi_sensor(data_path, model_config, verbose=True):
    """
    Load FFT data for multiple sensors with flexible folder support
    
    Args:
        data_path: Path to drone data folder (e.g., 'data/Parrot_Bebop_2/')
        model_config: Model configuration dictionary from config.py
        verbose: Print progress messages
        
    Returns:
        all_features: numpy array of shape (n_samples, n_features)
        all_labels: numpy array of shape (n_samples,)
        feature_dim: int, number of features per sample
    """
    # Extract configuration
    data_type = model_config['data_type']
    window_size = model_config['window_size']
    use_gyro = model_config.get('use_gyro', True)
    accel_range = model_config.get('accel_range', '16g')
    gyro_range = model_config.get('gyro_range', '1000dps')
    
    # Get FFT folder parameters from model name
    # Format: B-FFT-AG-128-20 means 128 window, 20 classes
    # But actual folder could be 128_Hann_20_52 or 128_Hann_16_36
    fft_folder = model_config.get('fft_folder', None)
    
    if fft_folder is None:
        raise ValueError("FFT folder not specified in model config")
    
    # Auto-detect drone type
    drone_type, expected_classes = detect_drone_type(data_path)
    
    # Construct full path to FFT folder
    fft_path = Path(data_path) / 'FFT_data' / fft_folder
    
    if not fft_path.exists():
        raise ValueError(f"FFT folder not found: {fft_path}")
    
    if verbose:
        print(f"\nLoading FFT data from: {fft_path}")
        print(f"Drone type: {drone_type} (expecting {expected_classes} classes)")
        print(f"Window size: {window_size}")
        print(f"Use gyroscope: {use_gyro}")
    
    # Handle Bebop (separate files) vs Solo (combined files)
    if drone_type == 'Bebop':
        return load_bebop_fft(fft_path, accel_range, gyro_range, use_gyro, 
                             expected_classes, verbose)
    else:  # Solo
        return load_solo_fft(fft_path, use_gyro, expected_classes, verbose)


def load_bebop_fft(fft_path, accel_range, gyro_range, use_gyro, 
                   expected_classes, verbose):
    """
    Load Bebop FFT data (separate ACCEL and GYRO files)
    
    Bebop file structure:
    - Bebop2_16g_FFT_ACCEL_128_Hann_20_52_0000.csv (accelerometer)
    - Bebop2_1000dps_FFT_GYRO_128_Hann_20_52_0000.csv (gyroscope)
    """
    all_features = []
    all_labels = []
    
    # Find all accelerometer files
    accel_pattern = f'Bebop2_{accel_range}_FFT_ACCEL_*.csv'
    accel_files = sorted(glob.glob(os.path.join(fft_path, accel_pattern)))
    
    if len(accel_files) == 0:
        raise ValueError(f"No accelerometer files found with pattern: {accel_pattern}")
    
    if verbose:
        print(f"Found {len(accel_files)} accelerometer files")
    
    # Get fault class mapping for Bebop
    fault_mapping = config.get_fault_class_mapping('bebop')

    # Process each accelerometer file
    for accel_file in accel_files:
        # Extract fault code from filename
        fault_code = parse_fft_filename(os.path.basename(accel_file))

        # Map fault code to class label
        if fault_code not in fault_mapping:
            if verbose:
                print(f"⚠️  Unknown fault code '{fault_code}' in {os.path.basename(accel_file)}, skipping")
            continue
        label = fault_mapping[fault_code]
        
        # Load accelerometer data
        accel_data = load_fft_single_file(accel_file)
        if accel_data is None:
            continue
        
        # If using gyroscope, load corresponding gyro file
        if use_gyro:
            # Construct gyro filename
            accel_basename = os.path.basename(accel_file)
            gyro_basename = accel_basename.replace(
                f'{accel_range}_FFT_ACCEL_',
                f'{gyro_range}_FFT_GYRO_'
            )
            gyro_file = os.path.join(fft_path, gyro_basename)
            
            if os.path.exists(gyro_file):
                gyro_data = load_fft_single_file(gyro_file)
                if gyro_data is not None:
                    # Concatenate accel and gyro features
                    combined_features = np.hstack([accel_data, gyro_data])
                else:
                    combined_features = accel_data
            else:
                if verbose:
                    print(f"Warning: Gyro file not found for {accel_basename}")
                combined_features = accel_data
        else:
            combined_features = accel_data
        
        # Add to dataset
        n_samples = combined_features.shape[0]
        all_features.append(combined_features)
        all_labels.extend([label] * n_samples)
    
    # Convert to numpy arrays
    all_features = np.vstack(all_features)
    all_labels = np.array(all_labels)
    
    # Verify class count
    unique_labels = np.unique(all_labels)
    actual_classes = len(unique_labels)
    
    if verbose:
        print(f"\nData loaded:")
        print(f"  Total samples: {len(all_labels)}")
        print(f"  Features per sample: {all_features.shape[1]}")
        print(f"  Classes found: {actual_classes} (expected: {expected_classes})")
        
        if actual_classes != expected_classes:
            print(f"  ⚠️  WARNING: Class count mismatch!")
            print(f"  Found classes: {sorted(unique_labels)}")
    
    return all_features, all_labels, all_features.shape[1]


def load_solo_fft(fft_path, use_gyro, expected_classes, verbose):
    """
    Load Solo FFT data (combined ACCEL+GYRO+BAR files)
    
    Solo file structure:
    - Solo_FFT_ACCEL_XYZ_GYRO_XYZ_BAR_16g_2kdps_16bit_128_Hann_1_65_0000.csv
    """
    all_features = []
    all_labels = []
    
    # Find all Solo files (already combined)
    solo_pattern = 'Solo_FFT_*.csv'
    solo_files = sorted(glob.glob(os.path.join(fft_path, solo_pattern)))
    
    if len(solo_files) == 0:
        raise ValueError(f"No Solo files found with pattern: {solo_pattern}")
    
    if verbose:
        print(f"Found {len(solo_files)} Solo FFT files (combined sensors)")

    # Get fault class mapping for Solo
    fault_mapping = config.get_fault_class_mapping('solo')

    # Process each file
    for solo_file in solo_files:
        # Extract fault code
        fault_code = parse_fft_filename(os.path.basename(solo_file))

        # Map fault code to class label
        if fault_code not in fault_mapping:
            if verbose:
                print(f"⚠️  Unknown fault code '{fault_code}' in {os.path.basename(solo_file)}, skipping")
            continue
        label = fault_mapping[fault_code]
        
        # Load combined data
        combined_data = load_fft_single_file(solo_file)
        if combined_data is None:
            continue
        
        # Solo files already have all sensors combined
        # If not using gyro, we'd need to slice columns (but typically use all)
        features = combined_data
        
        # Add to dataset
        n_samples = features.shape[0]
        all_features.append(features)
        all_labels.extend([label] * n_samples)
    
    # Convert to numpy arrays
    all_features = np.vstack(all_features)
    all_labels = np.array(all_labels)
    
    # Verify class count
    unique_labels = np.unique(all_labels)
    actual_classes = len(unique_labels)
    
    if verbose:
        print(f"\nData loaded:")
        print(f"  Total samples: {len(all_labels)}")
        print(f"  Features per sample: {all_features.shape[1]}")
        print(f"  Classes found: {actual_classes} (expected: {expected_classes})")
        
        if actual_classes != expected_classes:
            print(f"  ⚠️  WARNING: Class count mismatch!")
            print(f"  Found classes: {sorted(unique_labels)}")
    
    return all_features, all_labels, all_features.shape[1]


def create_dataloaders(model_name, batch_size=64, test_size=0.2, val_size=0.1, 
                      random_state=42, verbose=True):
    """
    Create train/val/test dataloaders for FFT data
    
    Args:
        model_name: Model identifier (e.g., 'B-FFT-AG-128-20')
        batch_size: Batch size for DataLoader
        test_size: Fraction of data for testing
        val_size: Fraction of training data for validation
        random_state: Random seed for reproducibility
        verbose: Print progress messages
        
    Returns:
        train_loader: Training DataLoader
        val_loader: Validation DataLoader
        test_loader: Test DataLoader
        input_dim: Number of input features
    """
    # Get model configuration
    model_config = config.get_model_config(model_name)
    
    if model_config['data_type'] != 'fft':
        raise ValueError(f"Model {model_name} is not an FFT model!")
    
    # Get drone configuration
    drone = model_config['drone']
    drone_config = config.DRONE_CONFIG[drone]
    data_path = drone_config['data_path']
    
    # Load data
    if verbose:
        print(f"\n{'='*80}")
        print(f"Creating FFT dataloaders for: {model_name}")
        print(f"{'='*80}")
    
    features, labels, feature_dim = load_fft_multi_sensor(
        data_path, 
        model_config, 
        verbose=verbose
    )
    
    # Normalize features
    if verbose:
        print("\nNormalizing features...")
    scaler = StandardScaler()
    features = scaler.fit_transform(features)
    
    # Split data
    X_temp, X_test, y_temp, y_test = train_test_split(
        features, labels, test_size=test_size, random_state=random_state, stratify=labels
    )
    
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=val_size, random_state=random_state, stratify=y_temp
    )
    
    if verbose:
        print(f"\nData split:")
        print(f"  Training samples:   {len(y_train)}")
        print(f"  Validation samples: {len(y_val)}")
        print(f"  Test samples:       {len(y_test)}")
        print(f"  Feature dimension:  {feature_dim}")
    
    # Create datasets
    train_dataset = FFTDataset(X_train, y_train)
    val_dataset = FFTDataset(X_val, y_val)
    test_dataset = FFTDataset(X_test, y_test)
    
    # Create dataloaders
    train_loader = DataLoader(
        train_dataset, batch_size=batch_size, shuffle=True, num_workers=0
    )
    val_loader = DataLoader(
        val_dataset, batch_size=batch_size, shuffle=False, num_workers=0
    )
    test_loader = DataLoader(
        test_dataset, batch_size=batch_size, shuffle=False, num_workers=0
    )
    
    if verbose:
        print(f"\nDataLoaders created successfully!")
        print(f"{'='*80}\n")
    
    return train_loader, val_loader, test_loader, feature_dim


# Test function
if __name__ == '__main__':
    print("Testing FFT Data Loader...")
    print("="*80)
    
    # Test Bebop FFT model
    try:
        train_loader, val_loader, test_loader, input_dim = create_dataloaders(
            'B-FFT-AG-128-20',
            batch_size=64,
            verbose=True
        )
        print(f"\n✓ Bebop FFT loader test PASSED")
        print(f"  Input dimension: {input_dim}")
    except Exception as e:
        print(f"\n✗ Bebop FFT loader test FAILED: {e}")
    
    print("\n" + "="*80)