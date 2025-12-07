"""
Normalized Data Loader for UAV Fault Detection
Author: Shivam
Institution: Cal Poly Pomona

This loader handles normalized time-domain data for both Bebop and Solo drones.

Data Structure:
- Bebop: 24 columns (accelerometer + gyroscope, 4 motors × 6 axes)
- Solo: 28 columns (24 IMU + 4 barometer columns)
- Values normalized to approximately ±1 range
- CSV format with header row

Normalization Ranges:
- Bebop Accelerometer: -1 = -16g, +1 = +16g
- Bebop Gyroscope: -1 = -1000dps, +1 = +1000dps
- Solo Accelerometer: -1 = -16g, +1 = +16g
- Solo Gyroscope: -1 = -2000dps, +1 = +2000dps (DIFFERENT!)
- Solo Barometer: 0 to +1 range

Filename Format:
- Bebop: Bebop2_16g_1kdps_normalized_{ABCD}.csv
- Solo: Solo_ACCEL_16g_GYRO_2kdps_BAR_16bit_normalized_{ABCD}.csv
- Fault code: Last 4 digits before .csv extension
"""

import os
import numpy as np
import pandas as pd
import torch
from torch.utils.data import Dataset
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import glob


class NormalizedDataset(Dataset):
    """
    PyTorch Dataset for UAV normalized sensor data.
    
    Handles both Bebop (24 columns) and Solo (28 columns) normalized data
    with sliding window feature extraction.
    """
    
    def __init__(
        self,
        data_path: str,
        drone_type: str,
        sensors: List[str],
        window_size: int,
        fault_mapping: Dict[str, int],
        stride: int = 1,
        split: str = 'train',
        train_ratio: float = 0.70,
        val_ratio: float = 0.15,
        random_seed: int = 42
    ):
        """
        Initialize Normalized Dataset Loader.
        
        Args:
            data_path: Path to Normalized_data folder
            drone_type: 'bebop' or 'solo'
            sensors: List of sensors to use ['accelerometer', 'gyroscope', 'barometer']
            window_size: Number of consecutive samples per window
            fault_mapping: Dictionary mapping fault codes to class labels
            stride: Stride for sliding window (default=1 for maximum data)
            split: 'train', 'val', or 'test'
            train_ratio: Ratio of training data
            val_ratio: Ratio of validation data
            random_seed: Random seed for reproducibility
        """
        self.data_path = Path(data_path)
        self.drone_type = drone_type.lower()
        self.sensors = sensors
        self.window_size = window_size
        self.fault_mapping = fault_mapping
        self.stride = stride
        self.split = split
        self.train_ratio = train_ratio
        self.val_ratio = val_ratio
        self.random_seed = random_seed
        
        # Expected column counts
        self.expected_columns = {
            'bebop': 24,  # 4 motors × 6 axes (3 accel + 3 gyro)
            'solo': 28    # 4 motors × 7 axes (3 accel + 3 gyro + 1 baro)
        }
        
        # Validate drone type
        if self.drone_type not in ['bebop', 'solo']:
            raise ValueError(f"drone_type must be 'bebop' or 'solo', got '{self.drone_type}'")
        
        # Load and prepare data
        print(f"\n📦 Loading Normalized data...")
        print(f"Drone type: {self.drone_type.capitalize()}")
        print(f"Data path: {self.data_path}")
        print(f"Window size: {self.window_size}")
        print(f"Sensors: {', '.join(sensors)}")
        
        self.windows, self.labels = self._load_data()
        
        # Split data
        self._split_data()
        
        # Calculate input dimension
        self.input_dim = len(self.windows[0])
        
        print(f"\n✓ Data loaded successfully")
        print(f"  Input dimension: {self.input_dim}")
        print(f"  Total windows: {len(self.windows)}")
        print(f"  Split: {self.split}")
        print(f"  Classes: {len(set(self.labels))}")
        
    def _load_data(self) -> Tuple[List[np.ndarray], List[int]]:
        """
        Load all CSV files and create sliding windows.
        
        Returns:
            Tuple of (windows, labels)
        """
        # Find all normalized CSV files
        csv_files = sorted(glob.glob(str(self.data_path / "*.csv")))
        
        # Filter out README files
        csv_files = [f for f in csv_files if 'readme' not in Path(f).name.lower()]
        
        if len(csv_files) == 0:
            raise FileNotFoundError(f"No CSV files found in {self.data_path}")
        
        print(f"Found {len(csv_files)} normalized CSV files")
        
        all_windows = []
        all_labels = []
        
        # Expected column count for this drone
        expected_cols = self.expected_columns[self.drone_type]
        
        for csv_file in csv_files:
            # Extract fault code from filename
            fault_code = self._extract_fault_code(csv_file)
            
            if fault_code not in self.fault_mapping:
                print(f"⚠️  Warning: Unknown fault code '{fault_code}' in {Path(csv_file).name}, skipping...")
                continue
            
            label = self.fault_mapping[fault_code]
            
            # Read CSV file (skip header row)
            try:
                data = pd.read_csv(csv_file, header=0)
                values = data.values  # Convert to numpy array
                
                # Verify column count
                if values.shape[1] != expected_cols:
                    print(f"⚠️  Warning: Expected {expected_cols} columns but got {values.shape[1]} in {Path(csv_file).name}")
                    print(f"    This file will be skipped.")
                    continue
                
            except Exception as e:
                print(f"⚠️  Error reading {Path(csv_file).name}: {e}")
                continue
            
            # Create sliding windows
            windows = self._create_windows(values)
            
            # Add windows and labels
            all_windows.extend(windows)
            all_labels.extend([label] * len(windows))
        
        if len(all_windows) == 0:
            raise ValueError("No valid data windows created. Check your data files.")
        
        # Convert to numpy arrays
        all_windows = np.array(all_windows, dtype=np.float32)
        all_labels = np.array(all_labels, dtype=np.int64)
        
        print(f"\n📊 Data Summary:")
        print(f"  Total samples: {len(csv_files)}")
        print(f"  Total windows created: {len(all_windows)}")
        print(f"  Features per window: {all_windows[0].shape[0]}")
        print(f"  Classes found: {len(set(all_labels))}")
        
        return all_windows.tolist(), all_labels.tolist()
    
    def _extract_fault_code(self, filename: str) -> str:
        """
        Extract fault code from filename.
        
        Args:
            filename: Full path to CSV file
            
        Returns:
            4-digit fault code string
            
        Examples:
            Bebop2_16g_1kdps_normalized_0000.csv -> '0000'
            Solo_ACCEL_16g_GYRO_2kdps_BAR_16bit_normalized_1122.csv -> '1122'
        """
        # Get filename without path
        name = Path(filename).name
        
        # Extract last 4 digits before .csv
        # Format: ..._{ABCD}.csv
        fault_code = name.split('.csv')[0][-4:]
        
        return fault_code
    
    def _create_windows(self, data: np.ndarray) -> List[np.ndarray]:
        """
        Create sliding windows from time-series data.
        
        Args:
            data: Array of shape (num_samples, num_features)
            
        Returns:
            List of flattened window arrays
        """
        windows = []
        num_samples = len(data)
        
        # Create sliding windows
        for i in range(0, num_samples - self.window_size + 1, self.stride):
            # Extract window
            window = data[i:i + self.window_size]  # Shape: (window_size, num_features)
            
            # Flatten window for feedforward network
            window_flat = window.flatten()  # Shape: (window_size * num_features,)
            
            windows.append(window_flat)
        
        return windows
    
    def _split_data(self):
        """Split data into train/val/test sets."""
        # Set random seed for reproducibility
        np.random.seed(self.random_seed)
        
        # Create indices
        num_samples = len(self.windows)
        indices = np.arange(num_samples)
        
        # Shuffle indices
        np.random.shuffle(indices)
        
        # Calculate split points
        train_end = int(num_samples * self.train_ratio)
        val_end = train_end + int(num_samples * self.val_ratio)
        
        # Split indices
        if self.split == 'train':
            selected_indices = indices[:train_end]
        elif self.split == 'val':
            selected_indices = indices[train_end:val_end]
        elif self.split == 'test':
            selected_indices = indices[val_end:]
        else:
            raise ValueError(f"split must be 'train', 'val', or 'test', got '{self.split}'")
        
        # Apply split
        self.windows = [self.windows[i] for i in selected_indices]
        self.labels = [self.labels[i] for i in selected_indices]
        
        print(f"  {self.split.capitalize()} samples: {len(self.windows)}")
    
    def __len__(self) -> int:
        """Return number of windows in dataset."""
        return len(self.windows)
    
    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Get a single window and its label.
        
        Args:
            idx: Index of the window
            
        Returns:
            Tuple of (window_tensor, label_tensor)
        """
        # Get window and label
        window = self.windows[idx]
        label = self.labels[idx]
        
        # Convert to tensors
        window_tensor = torch.from_numpy(np.array(window, dtype=np.float32))
        label_tensor = torch.tensor(label, dtype=torch.long)
        
        return window_tensor, label_tensor
    
    def get_input_dim(self) -> int:
        """Return the input dimension for the model."""
        return self.input_dim


# ============================================================================
# TESTING AND VALIDATION
# ============================================================================

def test_normalized_loader():
    """Test the normalized data loader with sample data."""
    print("\n" + "="*80)
    print("TESTING NORMALIZED DATA LOADER")
    print("="*80)
    
    # Test configurations
    test_configs = [
        {
            'name': 'Bebop Normalized',
            'data_path': r'C:\CS-6950\UAV_Fault_Detection\data\Parrot_Bebop_2\Normalized_data',
            'drone_type': 'bebop',
            'fault_mapping': {
                '0000': 0, '0001': 1, '0010': 2, '0100': 3, '0200': 4,
                '1000': 5, '2000': 6, '0020': 7, '0002': 8, '1100': 9,
                '1020': 10, '1002': 11, '0120': 12, '0102': 13, '0022': 14,
                '1120': 15, '1102': 16, '1022': 17, '0122': 18, '1122': 19
            },
            'num_classes': 20,
            'expected_cols': 24
        },
        {
            'name': 'Solo Normalized',
            'data_path': r'C:\CS-6950\UAV_Fault_Detection\data\3DR_Solo\Normalized_data',
            'drone_type': 'solo',
            'fault_mapping': {
                '0000': 0, '0001': 1, '0010': 2, '0200': 3,
                '2000': 4, '2010': 5, '2001': 6, '0210': 7, '0201': 8
            },
            'num_classes': 9,
            'expected_cols': 28
        }
    ]
    
    for config in test_configs:
        print(f"\n{'='*80}")
        print(f"Testing: {config['name']}")
        print(f"{'='*80}")
        
        try:
            # Create dataset
            dataset = NormalizedDataset(
                data_path=config['data_path'],
                drone_type=config['drone_type'],
                sensors=['accelerometer', 'gyroscope'] if config['drone_type'] == 'bebop' 
                        else ['accelerometer', 'gyroscope', 'barometer'],
                window_size=32,
                fault_mapping=config['fault_mapping'],
                split='train'
            )
            
            # Verify dimensions
            expected_input_dim = config['expected_cols'] * 32
            actual_input_dim = dataset.get_input_dim()
            
            print(f"\n✓ Dataset created successfully!")
            print(f"  Expected input dim: {expected_input_dim}")
            print(f"  Actual input dim: {actual_input_dim}")
            print(f"  Match: {'✓ YES' if expected_input_dim == actual_input_dim else '✗ NO'}")
            
            # Test data loading
            sample_window, sample_label = dataset[0]
            print(f"\n✓ Sample data accessed successfully!")
            print(f"  Window shape: {sample_window.shape}")
            print(f"  Label: {sample_label.item()}")
            print(f"  Window stats: min={sample_window.min():.3f}, max={sample_window.max():.3f}, mean={sample_window.mean():.3f}")
            
            # Verify class distribution
            unique_labels = set(dataset.labels)
            print(f"\n✓ Class distribution:")
            print(f"  Unique classes: {len(unique_labels)}")
            print(f"  Expected classes: {config['num_classes']}")
            print(f"  Classes found: {sorted(unique_labels)}")
            
            if len(unique_labels) == config['num_classes']:
                print(f"  ✓ All {config['num_classes']} classes present!")
            else:
                print(f"  ⚠️  Warning: Expected {config['num_classes']} classes but found {len(unique_labels)}")
            
        except Exception as e:
            print(f"\n✗ Error testing {config['name']}: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*80)
    print("TESTING COMPLETE")
    print("="*80)


def create_dataloaders(
    model_name: str,
    batch_size: int = 64,
    verbose: bool = True
):
    """
    Create train/val/test dataloaders for normalized data.

    This function matches the interface expected by main_train.py

    Args:
        model_name: Model name from config (e.g., 'B-NORM-AG-32-20')
        batch_size: Batch size for DataLoader
        verbose: Print progress information

    Returns:
        train_loader: Training DataLoader
        val_loader: Validation DataLoader
        test_loader: Test DataLoader
        input_dim: Input dimension for the model
    """
    import config
    from torch.utils.data import DataLoader

    # Get model configuration
    model_config = config.get_model_config(model_name)

    if model_config['data_type'] != 'normalized':
        raise ValueError(f"Model {model_name} is not a normalized model!")

    # Get drone configuration
    drone = model_config['drone']
    drone_config = config.DRONE_CONFIG[drone]
    data_path = drone_config['data_path']

    # Get fault class mapping (dictionary: fault_code -> class_label)
    fault_mapping = config.get_fault_class_mapping(drone)

    # Construct path to normalized data folder
    if drone == 'bebop':
        norm_path = Path(data_path) / 'Normalized_data'
    else:  # solo
        norm_path = Path(data_path) / 'Normalized_data' / 'Normalized_data_ACCEL_GYRO_BAR'

    if verbose:
        print(f"\n{'='*80}")
        print(f"Creating normalized dataloaders for: {model_name}")
        print(f"{'='*80}")
        print(f"Data path: {norm_path}")

    # Get sensors from config
    sensors = model_config['sensors']
    window_size = model_config['window_size']

    # Create datasets for each split
    train_dataset = NormalizedDataset(
        data_path=str(norm_path),
        drone_type=drone,
        sensors=sensors,
        window_size=window_size,
        fault_mapping=fault_mapping,
        stride=8,  # Memory efficient: creates ~215K windows instead of 1.7M
        split='train',
        train_ratio=0.70,
        val_ratio=0.15,
        random_seed=42
    )

    val_dataset = NormalizedDataset(
        data_path=str(norm_path),
        drone_type=drone,
        sensors=sensors,
        window_size=window_size,
        fault_mapping=fault_mapping,
        stride=8,  # Memory efficient,
        split='val',
        train_ratio=0.70,
        val_ratio=0.15,
        random_seed=42
    )

    test_dataset = NormalizedDataset(
        data_path=str(norm_path),
        drone_type=drone,
        sensors=sensors,
        window_size=window_size,
        fault_mapping=fault_mapping,
        stride=8,  # Memory efficient,
        split='test',
        train_ratio=0.70,
        val_ratio=0.15,
        random_seed=42
    )

    # Create dataloaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=0
    )

    val_loader = DataLoader(
        val_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=0
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=0
    )

    # Get input dimension
    input_dim = train_dataset.get_input_dim()

    if verbose:
        print(f"\n✓ DataLoaders created successfully!")
        print(f"  Input dimension: {input_dim}")
        print(f"  Training samples: {len(train_dataset)}")
        print(f"  Validation samples: {len(val_dataset)}")
        print(f"  Test samples: {len(test_dataset)}")
        print(f"{'='*80}\n")

    return train_loader, val_loader, test_loader, input_dim


if __name__ == "__main__":
    # Run tests
    test_normalized_loader()