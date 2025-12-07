"""
DWT Dataset Loader for UAV Fault Detection
Handles loading and preprocessing of Discrete Wavelet Transform data
"""

import torch
from torch.utils.data import Dataset, DataLoader
import numpy as np
import pandas as pd
from pathlib import Path
from typing import List, Tuple, Dict
import glob
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DWTDataset(Dataset):
    """
    PyTorch Dataset for DWT (Discrete Wavelet Transform) UAV fault detection data
    
    Args:
        data_path: Path to the DWT_data folder
        drone_type: 'bebop' or 'solo'
        sensors: List of sensors to include ['accelerometer', 'gyroscope']
        window_size: Window size for DWT (4, 8, 16, 32)
        fault_codes: List of fault codes to include
        transform: Optional transform to apply
        normalize: Whether to normalize the data
    """
    
    def __init__(
        self,
        data_path: Path,
        drone_type: str,
        sensors: List[str],
        window_size: int,
        fault_codes: List[str],
        transform=None,
        normalize: bool = True
    ):
        self.data_path = Path(data_path) / "DWT_data"
        self.drone_type = drone_type.lower()
        self.sensors = sensors
        self.window_size = window_size
        self.fault_codes = fault_codes
        self.transform = transform
        self.normalize = normalize
        
        # Sensor configuration
        self.sensor_config = {
            'accelerometer': {
                'bebop': 'ACCEL_XYZ_16g',
                'solo': 'ACCEL_XYZ_16g'
            },
            'gyroscope': {
                'bebop': 'GYRO_XYZ_1kdps',
                'solo': 'GYRO_XYZ_2kdps'
            }
        }
        
        # Storage for data and labels
        self.data = []
        self.labels = []
        self.file_paths = []
        self.scaler = StandardScaler() if normalize else None
        
        # Load data
        self._load_data()
        
        # Create label mapping
        self.label_to_idx = {code: idx for idx, code in enumerate(sorted(set(self.labels)))}
        self.idx_to_label = {idx: code for code, idx in self.label_to_idx.items()}
        
        # Convert labels to indices
        self.label_indices = [self.label_to_idx[label] for label in self.labels]
        
        logger.info(f"Dataset loaded: {len(self.data)} samples, "
                   f"{len(self.label_to_idx)} classes")
    
    def _load_data(self):
        """Load all DWT data files matching the configuration"""
        logger.info(f"Loading {self.drone_type.upper()} DWT data...")
        logger.info(f"Sensors: {self.sensors}, Window size: {self.window_size}")
        logger.info(f"Looking in: {self.data_path}")
        
        # Build filename patterns for each sensor
        all_sensor_data = []
        
        for sensor in self.sensors:
            sensor_str = self.sensor_config[sensor][self.drone_type]
            
            # Pattern: {Drone}_DWT_{SENSOR}_{WINDOW}_db4_*_{FAULT_CODE}.csv
            drone_prefix = "Bebop" if self.drone_type == "bebop" else "Solo"
            
            for fault_code in self.fault_codes:
                # Find all files matching this pattern
                pattern = f"{drone_prefix}_DWT_{sensor_str}_{self.window_size}_db4_*_{fault_code}.csv"
                matching_files = glob.glob(str(self.data_path / pattern))
                
                if not matching_files:
                    logger.warning(f"No files found for pattern: {pattern}")
                    continue
                
                # Load each file
                for file_path in matching_files:
                    try:
                        # Load CSV without header (pure numerical data)
                        sensor_data = np.loadtxt(file_path, delimiter=',')
                        
                        if len(sensor_data.shape) == 1:
                            sensor_data = sensor_data.reshape(1, -1)
                        
                        # Store this sensor's data temporarily
                        if sensor == self.sensors[0]:  # First sensor
                            # Initialize storage for this fault code
                            for i in range(len(sensor_data)):
                                all_sensor_data.append({
                                    'fault_code': fault_code,
                                    'file_path': file_path,
                                    'data': [sensor_data[i]]
                                })
                        else:  # Additional sensors
                            # This assumes files for different sensors have same # of samples
                            # Add to existing data structure
                            logger.warning(f"Multi-sensor loading needs proper file alignment")
                    
                    except Exception as e:
                        logger.error(f"Error loading {file_path}: {e}")
                        continue
        
        # Convert to final format
        if not all_sensor_data:
            raise ValueError("No data files found! Check your data_path and fault_codes.")
        
        # For single sensor
        if len(self.sensors) == 1:
            for item in all_sensor_data:
                self.data.append(item['data'][0])
                self.labels.append(item['fault_code'])
                self.file_paths.append(item['file_path'])
        
        # Convert to numpy array
        self.data = np.array(self.data, dtype=np.float32)
        
        # Normalize if requested
        if self.normalize and len(self.data) > 0:
            logger.info("Normalizing data...")
            self.data = self.scaler.fit_transform(self.data)
        
        logger.info(f"Loaded {len(self.data)} samples with shape {self.data.shape}")
        logger.info(f"Fault code distribution: {dict(zip(*np.unique(self.labels, return_counts=True)))}")
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        """Get a single sample"""
        # Get data and label
        data = self.data[idx]
        label = self.label_indices[idx]
        
        # Convert to tensors
        data = torch.FloatTensor(data)
        label = torch.LongTensor([label])[0]
        
        # Apply transform if specified
        if self.transform:
            data = self.transform(data)
        
        return data, label
    
    def get_label_name(self, idx):
        """Convert label index back to fault code"""
        return self.idx_to_label[idx]
    
    def get_class_weights(self):
        """Calculate class weights for handling class imbalance"""
        unique, counts = np.unique(self.label_indices, return_counts=True)
        total = len(self.label_indices)
        weights = total / (len(unique) * counts)
        return torch.FloatTensor(weights)


def load_dwt_multi_sensor(
    data_path: Path,
    drone_type: str,
    sensors: List[str],
    window_size,  # Can be int or dict
    fault_codes: List[str],
    normalize: bool = True
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Load and combine data from multiple sensors

    Args:
        window_size: Can be int (same for all sensors) or dict (per sensor)
                     e.g., 16 or {'accelerometer': 64, 'gyroscope': 16}

    Returns:
        data: Combined data array (N_samples, N_features)
        labels: Array of fault code labels
    """
    logger.info(f"Loading multi-sensor DWT data: {sensors}")
    logger.info(f"Window size config: {window_size}")

    all_data = {}
    data_path = Path(data_path) / "DWT_data"

    sensor_config = {
        'accelerometer': {
            'bebop': 'ACCEL_XYZ_16g',
            'solo': 'ACCEL_XYZ_16g'
        },
        'gyroscope': {
            'bebop': 'GYRO_XYZ_1kdps',
            'solo': 'GYRO_XYZ_2kdps'
        }
    }

    drone_prefix = "Bebop" if drone_type.lower() == "bebop" else "Solo"

    # Load each sensor separately
    for sensor in sensors:
        sensor_str = sensor_config[sensor][drone_type.lower()]
        sensor_data_list = []
        sensor_labels_list = []

        # Get window size for this sensor
        if isinstance(window_size, dict):
            sensor_window_size = window_size[sensor]
        else:
            sensor_window_size = window_size

        logger.info(f"Loading {sensor} with window size {sensor_window_size}")

        for fault_code in fault_codes:
            pattern = f"{drone_prefix}_DWT_{sensor_str}_{sensor_window_size}_db4_*_{fault_code}.csv"
            matching_files = glob.glob(str(data_path / pattern))
            
            for file_path in sorted(matching_files):  # Sort for consistent ordering
                try:
                    data = np.loadtxt(file_path, delimiter=',')
                    if len(data.shape) == 1:
                        data = data.reshape(1, -1)
                    
                    sensor_data_list.append(data)
                    sensor_labels_list.extend([fault_code] * len(data))
                except Exception as e:
                    logger.error(f"Error loading {file_path}: {e}")
        
        if sensor_data_list:
            all_data[sensor] = {
                'data': np.vstack(sensor_data_list),
                'labels': sensor_labels_list
            }
    
    # Verify all sensors have same number of samples
    sample_counts = [len(all_data[s]['labels']) for s in sensors]
    if len(set(sample_counts)) > 1:
        logger.warning(f"Sensors have different sample counts: {dict(zip(sensors, sample_counts))}")
        # Take minimum
        min_samples = min(sample_counts)
        for sensor in sensors:
            all_data[sensor]['data'] = all_data[sensor]['data'][:min_samples]
            all_data[sensor]['labels'] = all_data[sensor]['labels'][:min_samples]
    
    # Combine sensor data horizontally (concatenate features)
    combined_data = np.hstack([all_data[s]['data'] for s in sensors])
    combined_labels = all_data[sensors[0]]['labels']  # Labels should be same
    
    # Normalize if requested
    if normalize:
        logger.info("Normalizing combined data...")
        scaler = StandardScaler()
        combined_data = scaler.fit_transform(combined_data)
    
    logger.info(f"Combined data shape: {combined_data.shape}")
    logger.info(f"Number of samples: {len(combined_labels)}")
    
    return combined_data, np.array(combined_labels)


def create_dataloaders(
    data_path: Path,
    drone_type: str,
    sensors: List[str],
    window_size: int,
    fault_codes: List[str],
    batch_size: int = 64,
    train_split: float = 0.7,
    val_split: float = 0.15,
    test_split: float = 0.15,
    random_seed: int = 42,
    num_workers: int = 4,
    normalize: bool = True
) -> Tuple[DataLoader, DataLoader, DataLoader, Dict]:
    """
    Create train, validation, and test dataloaders
    
    Returns:
        train_loader, val_loader, test_loader, metadata
    """
    # Load combined data
    if len(sensors) > 1:
        data, labels = load_dwt_multi_sensor(
            data_path, drone_type, sensors, window_size, fault_codes, normalize
        )
    else:
        # Single sensor - use Dataset class
        dataset = DWTDataset(
            data_path, drone_type, sensors, window_size, fault_codes, normalize=normalize
        )
        data = dataset.data
        labels = dataset.labels
    
    # Create label mapping
    unique_labels = sorted(set(labels))
    label_to_idx = {code: idx for idx, code in enumerate(unique_labels)}
    label_indices = np.array([label_to_idx[label] for label in labels])
    
    # Split data
    # First split: train + (val + test)
    X_train, X_temp, y_train, y_temp = train_test_split(
        data, label_indices,
        test_size=(val_split + test_split),
        random_state=random_seed,
        stratify=label_indices
    )
    
    # Second split: val and test
    relative_test_size = test_split / (val_split + test_split)
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp,
        test_size=relative_test_size,
        random_state=random_seed,
        stratify=y_temp
    )
    
    logger.info(f"Data split - Train: {len(X_train)}, Val: {len(X_val)}, Test: {len(X_test)}")
    
    # Create TensorDatasets
    train_dataset = torch.utils.data.TensorDataset(
        torch.FloatTensor(X_train),
        torch.LongTensor(y_train)
    )
    val_dataset = torch.utils.data.TensorDataset(
        torch.FloatTensor(X_val),
        torch.LongTensor(y_val)
    )
    test_dataset = torch.utils.data.TensorDataset(
        torch.FloatTensor(X_test),
        torch.LongTensor(y_test)
    )
    
    # Create DataLoaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True
    )
    val_loader = DataLoader(
        val_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    # Metadata
    metadata = {
        'input_dim': data.shape[1],
        'num_classes': len(unique_labels),
        'label_to_idx': label_to_idx,
        'idx_to_label': {idx: code for code, idx in label_to_idx.items()},
        'fault_codes': unique_labels,
        'train_samples': len(X_train),
        'val_samples': len(X_val),
        'test_samples': len(X_test)
    }
    
    return train_loader, val_loader, test_loader, metadata


if __name__ == "__main__":
    # Test the data loader
    from config import BEBOP_DATA_PATH, DRONE_CONFIG
    
    drone_config = DRONE_CONFIG['bebop']
    
    print("Testing DWT Data Loader...")
    print(f"Data path: {BEBOP_DATA_PATH}")
    
    # Test loading
    train_loader, val_loader, test_loader, metadata = create_dataloaders(
        data_path=BEBOP_DATA_PATH,
        drone_type='bebop',
        sensors=['accelerometer', 'gyroscope'],
        window_size=16,
        fault_codes=drone_config['fault_codes'],
        batch_size=64,
        num_workers=0  # For testing
    )
    
    print(f"\nMetadata:")
    for key, value in metadata.items():
        if isinstance(value, dict) and len(value) > 5:
            print(f"  {key}: {type(value)} with {len(value)} items")
        else:
            print(f"  {key}: {value}")
    
    # Test getting a batch
    print(f"\nTesting batch retrieval...")
    data_batch, label_batch = next(iter(train_loader))
    print(f"Batch shape: {data_batch.shape}")
    print(f"Label shape: {label_batch.shape}")
    print(f"Data range: [{data_batch.min():.3f}, {data_batch.max():.3f}]")
