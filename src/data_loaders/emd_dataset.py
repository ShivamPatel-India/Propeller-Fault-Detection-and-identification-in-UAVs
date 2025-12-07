"""
EMD (Empirical Mode Decomposition) Dataset Loader for UAV Fault Detection
Handles Solo drone EMD data with separate ACCEL and GYRO folders
"""

import os
import numpy as np
import pandas as pd
from pathlib import Path
from typing import Tuple, List, Dict
import torch
from torch.utils.data import Dataset, DataLoader


class EMDDataset(Dataset):
    """
    Dataset class for EMD (Empirical Mode Decomposition) data
    
    EMD data structure:
    - 960 columns per file (no header)
    - 12 sensor channels × 5 IMF components × 16 window samples = 960
    - Separate folders for ACCEL and GYRO
    - 5,376 rows per file
    """
    
    def __init__(
        self,
        data_path: str,
        sensor_type: str,  # 'ACCEL' or 'GYRO'
        fault_mapping: Dict[str, int],
        split: str = 'train',
        train_ratio: float = 0.70,
        val_ratio: float = 0.15,
        random_seed: int = 42
    ):
        """
        Initialize EMD Dataset
        
        Args:
            data_path: Path to EMD_data folder
            sensor_type: 'ACCEL' or 'GYRO'
            fault_mapping: Dictionary mapping fault codes to class indices
            split: 'train', 'val', or 'test'
            train_ratio: Proportion of data for training
            val_ratio: Proportion of data for validation
            random_seed: Random seed for reproducibility
        """
        self.data_path = Path(data_path)
        self.sensor_type = sensor_type.upper()
        self.fault_mapping = fault_mapping
        self.split = split
        self.train_ratio = train_ratio
        self.val_ratio = val_ratio
        self.test_ratio = 1.0 - train_ratio - val_ratio
        self.random_seed = random_seed
        
        # Validate sensor type
        if self.sensor_type not in ['ACCEL', 'GYRO']:
            raise ValueError(f"sensor_type must be 'ACCEL' or 'GYRO', got '{sensor_type}'")
        
        print(f"\n{'='*80}")
        print(f"Loading EMD {self.sensor_type} data...")
        print(f"{'='*80}")
        print(f"Data path: {self.data_path}")
        print(f"Sensor type: {self.sensor_type}")
        print(f"Split: {split}")
        
        # Load data
        self.samples, self.labels = self._load_data()
        
        # Split data
        self._split_data()
        
        # Calculate input dimension (960 columns)
        self.input_dim = len(self.samples[0])
        
        print(f"\n✓ Data loaded successfully")
        print(f"  Input dimension: {self.input_dim}")
        print(f"  Total samples: {len(self.samples)}")
        print(f"  Split: {self.split}")
        print(f"  Classes: {len(set(self.labels))}")
        
    def _load_data(self) -> Tuple[List[np.ndarray], List[int]]:
        """
        Load EMD data from CSV files
        
        Returns:
            Tuple of (samples, labels)
        """
        # Determine folder name based on sensor type
        if self.sensor_type == 'ACCEL':
            folder_name = 'Solo_EMD_ACCEL_XYZ_16g_16_m5_1_80'
        else:  # GYRO
            folder_name = 'Solo_EMD_GYRO_XYZ_2kdps_16_m5_1_80'
        
        folder_path = self.data_path / folder_name
        
        if not folder_path.exists():
            raise FileNotFoundError(f"EMD {self.sensor_type} folder not found: {folder_path}")
        
        # Get all CSV files
        csv_files = sorted(list(folder_path.glob('*.csv')))
        
        if len(csv_files) == 0:
            raise FileNotFoundError(f"No CSV files found in {folder_path}")
        
        print(f"\nFound {len(csv_files)} EMD {self.sensor_type} CSV files")
        
        all_samples = []
        all_labels = []
        
        for csv_file in csv_files:
            # Extract fault code from filename
            fault_code = self._extract_fault_code(csv_file.name)
            
            if fault_code not in self.fault_mapping:
                print(f"⚠ Warning: Unknown fault code '{fault_code}' in {csv_file.name}, skipping...")
                continue
            
            label = self.fault_mapping[fault_code]
            
            print(f"  Loading {csv_file.name} (fault: {fault_code}, class: {label})...")
            
            # Load CSV (NO HEADER!)
            try:
                data = pd.read_csv(csv_file, header=None)
                
                # Verify column count
                if data.shape[1] != 960:
                    print(f"    ⚠ Warning: Expected 960 columns, got {data.shape[1]}")
                
                # Convert to numpy
                samples = data.values
                
                # Create labels for all samples
                labels = np.full(len(samples), label, dtype=np.int64)
                
                all_samples.append(samples)
                all_labels.append(labels)
                
                print(f"    Loaded {len(samples)} samples with {samples.shape[1]} features")
                
            except Exception as e:
                print(f"    ❌ Error loading {csv_file.name}: {e}")
                continue
        
        # Concatenate all data
        all_samples = np.vstack(all_samples)
        all_labels = np.concatenate(all_labels)
        
        print(f"\n📊 Data Summary:")
        print(f"  Total samples: {len(all_samples)}")
        print(f"  Features per sample: {all_samples.shape[1]}")
        print(f"  Classes found: {len(set(all_labels))}")
        print(f"  Label distribution: {np.bincount(all_labels)}")
        
        return all_samples.tolist(), all_labels.tolist()
    
    def _extract_fault_code(self, filename: str) -> str:
        """
        Extract fault code from EMD filename
        
        Example: Solo_EMD_ACCEL_XYZ_16g_16_m5_1_80_0210.csv -> '0210'
        
        Args:
            filename: EMD CSV filename
            
        Returns:
            4-digit fault code string
        """
        # Remove .csv extension
        name_without_ext = filename.replace('.csv', '')
        
        # Split by underscore
        parts = name_without_ext.split('_')
        
        # Last part is fault code
        fault_code = parts[-1]
        
        return fault_code
    
    def _split_data(self):
        """Split data into train/val/test sets"""
        np.random.seed(self.random_seed)
        
        # Get total number of samples
        n_samples = len(self.samples)
        
        # Create indices
        indices = np.arange(n_samples)
        np.random.shuffle(indices)
        
        # Calculate split points
        train_end = int(n_samples * self.train_ratio)
        val_end = train_end + int(n_samples * self.val_ratio)
        
        # Split indices
        if self.split == 'train':
            selected_indices = indices[:train_end]
        elif self.split == 'val':
            selected_indices = indices[train_end:val_end]
        elif self.split == 'test':
            selected_indices = indices[val_end:]
        else:
            raise ValueError(f"Invalid split: {self.split}")
        
        # Filter samples and labels
        self.samples = [self.samples[i] for i in selected_indices]
        self.labels = [self.labels[i] for i in selected_indices]
        
        print(f"  {self.split.capitalize()} samples: {len(self.samples)}")
    
    def __len__(self):
        return len(self.samples)
    
    def __getitem__(self, idx):
        sample = torch.FloatTensor(self.samples[idx])
        label = torch.LongTensor([self.labels[idx]])[0]
        return sample, label


def create_dataloaders(
    model_name: str,
    batch_size: int = 512,
    num_workers: int = 0,
    verbose: bool = True
) -> Tuple[DataLoader, DataLoader, DataLoader, int]:
    """
    Create train, validation, and test dataloaders for EMD data
    
    Args:
        model_name: Name of model (e.g., 'S-EMD-A-16-9' or 'S-EMD-G-16-9')
        batch_size: Batch size for dataloaders
        num_workers: Number of worker processes
        verbose: Print detailed information
        
    Returns:
        Tuple of (train_loader, val_loader, test_loader, input_dim)
    """
    # Import here to avoid circular imports
    import sys
    from pathlib import Path
    
    # Add project root to path
    project_root = Path(__file__).parent.parent.parent
    sys.path.insert(0, str(project_root))
    
    import config
    
    # Get model configuration
    if model_name not in config.MODELS_TO_BUILD:
        raise ValueError(f"Model '{model_name}' not found in config.MODELS_TO_BUILD")
    
    model_config = config.MODELS_TO_BUILD[model_name]
    
    # Get drone type
    drone = model_config['drone']
    if drone.lower() != 'solo':
        raise ValueError(f"EMD data only available for Solo, got '{drone}'")
    
    # Get sensor type from model name
    # S-EMD-A-16-9 -> ACCEL
    # S-EMD-G-16-9 -> GYRO
    if '-A-' in model_name:
        sensor_type = 'ACCEL'
    elif '-G-' in model_name:
        sensor_type = 'GYRO'
    else:
        raise ValueError(f"Cannot determine sensor type from model name: {model_name}")
    
    # Get drone configuration
    drone_config = config.DRONE_CONFIG[drone]
    
    # Path to EMD data
    emd_path = Path(drone_config['data_path']) / 'EMD_data'
    
    if verbose:
        print(f"\n{'='*80}")
        print(f"Creating EMD dataloaders for: {model_name}")
        print(f"{'='*80}")
        print(f"Drone type: {drone}")
        print(f"Sensor type: {sensor_type}")
        print(f"Data path: {emd_path}")
        print(f"Window size: {model_config['window_size']}")
    
    # Get fault mapping
    fault_mapping = drone_config['fault_codes']
    
    # Create datasets for each split
    train_dataset = EMDDataset(
        data_path=str(emd_path),
        sensor_type=sensor_type,
        fault_mapping=fault_mapping,
        split='train',
        train_ratio=0.70,
        val_ratio=0.15,
        random_seed=42
    )
    
    val_dataset = EMDDataset(
        data_path=str(emd_path),
        sensor_type=sensor_type,
        fault_mapping=fault_mapping,
        split='val',
        train_ratio=0.70,
        val_ratio=0.15,
        random_seed=42
    )
    
    test_dataset = EMDDataset(
        data_path=str(emd_path),
        sensor_type=sensor_type,
        fault_mapping=fault_mapping,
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
    
    if verbose:
        print(f"\n✓ Dataloaders created successfully")
        print(f"  Input dimension: {train_dataset.input_dim}")
        print(f"  Train batches: {len(train_loader)}")
        print(f"  Val batches: {len(val_loader)}")
        print(f"  Test batches: {len(test_loader)}")
    
    return train_loader, val_loader, test_loader, train_dataset.input_dim


if __name__ == "__main__":
    """Test the EMD dataset loader"""
    print("Testing EMD Dataset Loader...")
    
    # Test ACCEL
    print("\n" + "="*80)
    print("Testing ACCEL loader...")
    print("="*80)
    
    try:
        train_loader, val_loader, test_loader, input_dim = create_dataloaders(
            model_name='S-EMD-A-16-9',
            batch_size=512
        )
        
        # Test loading a batch
        batch_x, batch_y = next(iter(train_loader))
        print(f"\n✓ ACCEL Test passed!")
        print(f"  Batch shape: {batch_x.shape}")
        print(f"  Labels shape: {batch_y.shape}")
        print(f"  Input dimension: {input_dim}")
        
    except Exception as e:
        print(f"\n❌ ACCEL Test failed: {e}")
        import traceback
        traceback.print_exc()
    
    # Test GYRO
    print("\n" + "="*80)
    print("Testing GYRO loader...")
    print("="*80)
    
    try:
        train_loader, val_loader, test_loader, input_dim = create_dataloaders(
            model_name='S-EMD-G-16-9',
            batch_size=512
        )
        
        # Test loading a batch
        batch_x, batch_y = next(iter(train_loader))
        print(f"\n✓ GYRO Test passed!")
        print(f"  Batch shape: {batch_x.shape}")
        print(f"  Labels shape: {batch_y.shape}")
        print(f"  Input dimension: {input_dim}")
        
    except Exception as e:
        print(f"\n❌ GYRO Test failed: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*80)
    print("Testing complete!")
    print("="*80)