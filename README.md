# UAV Propeller Fault Detection using PADRE Dataset

**Author:** Shivam  
**Institution:** Cal Poly Pomona - Computer Science Masters  
**Project:** Final Project - UAV Fault Detection using Machine Learning

## Project Overview

This project implements multiple machine learning models for detecting and classifying propeller faults in Unmanned Aerial Vehicles (UAVs) using the PADRE (Propeller Anomaly Data Repository) dataset. The models are designed to meet real-time onboard deployment criteria.

### UAV Platforms
- **Parrot Bebop 2**: 20 fault classes
- **3DR Solo**: 9 fault classes

### Data Types Explored
- DWT (Discrete Wavelet Transform) - **Highest Priority**
- FFT (Fast Fourier Transform with Hann windowing) - **High Priority**
- Raw Time-Domain Data
- Normalized Time-Domain Data
- EMD (Empirical Mode Decomposition) - Optional

### Models to Build
Total: 10 models (6 critical, 4 medium priority)

**Parrot Bebop 2 (20 Classes):**
- B-DWT-A-16-20: DWT Accelerometer
- B-DWT-AG-16-20: DWT Accel+Gyro
- B-FFT-AG-128-20: FFT Accel+Gyro
- B-RAW-G-8-20: Raw Gyroscope
- B-NORM-AG-32-20: Normalized Accel+Gyro

**3DR Solo (9 Classes):**
- S-DWT-A-16-9: DWT Accelerometer
- S-DWT-AG-32-9: DWT Accel+Gyro
- S-FFT-AG-128-9: FFT Accel+Gyro+Barometer
- S-NORM-AG-32-9: Normalized Accel+Gyro
- S-RAW-G-8-9: Raw Gyroscope

## Project Timeline
- **Week 1**: Setup, Data Loaders, Model Architectures, Training Pipeline
- **Days 3-5**: Train all models (DWT → FFT → Raw/Normalized)
- **Day 6**: Real-time simulation, QAC/QACT metrics, comparative analysis
- **Day 7**: Report generation, GitHub organization

## Evaluation Metrics
- Standard: Accuracy, Precision, Recall, F1-Score, Confusion Matrix
- Custom PADRE Metrics:
  - **QAC** (Accurate Classification Quality): A^3.0 × √(ln(C))
  - **QACT** (Classification-Time Quality): A^3.0 × √(ln(C) / ln(1 + τ²))
  - Real-time feasibility: Processing time < 2ms

## Hardware
- **CPU**: Intel Core i5-i7 (4.21 GHz)
- **GPU**: NVIDIA GeForce MX130 (4GB dedicated)
- **RAM**: 16GB
- **Framework**: PyTorch with CUDA support

## Repository Structure
```
UAV_Fault_Detection/
├── data/                          # Link to actual PADRE data
├── src/
│   ├── data_loaders/             # Data loading utilities
│   ├── models/                   # Neural network architectures
│   ├── training/                 # Training scripts
│   ├── evaluation/               # Metrics and evaluation
│   └── utils/                    # Helper utilities
├── experiments/
│   ├── Bebop_DWT/               # DWT experiments for Bebop
│   ├── Bebop_FFT/               # FFT experiments for Bebop
│   ├── Solo_DWT/                # DWT experiments for Solo
│   └── Solo_FFT/                # FFT experiments for Solo
├── results/
│   ├── models/                  # Saved trained models
│   ├── plots/                   # Visualizations
│   └── metrics/                 # Performance metrics
├── docs/
│   └── FINAL_REPORT.md         # Comprehensive project report
├── requirements.txt
├── config.py
└── README.md
```

## Dataset

**Note:** Data files are not included in this repository due to their large size.

### Obtaining the PADRE Dataset

The PADRE (Propeller Anomaly Data Repository) dataset can be obtained from:
- **Official Source**: [PADRE Dataset Repository](https://github.com/your-dataset-link)
- **Alternative**: Contact the dataset authors (Puchalski et al., 2024)

### Dataset Structure

Once downloaded, place the data in the `data/` directory:
```
data/
├── Parrot_Bebop_2/
│   ├── DWT_data/
│   ├── FFT_data/
│   ├── Normalized_data/
│   ├── Raw_data/
│   └── Range_data/
└── 3DR_Solo/
    ├── DWT_data/
    ├── FFT_data/
    ├── EMD_data/
    ├── Normalized_data/
    ├── Raw_data/
    └── Range_data/
```

**Excluded from Git:**
- All `.csv` data files (too large)
- Trained models (`*.pth` files in `results/models/`)
- Generated plots and metrics (`results/plots/`, `results/metrics/`)

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Download and Configure Data
1. Download the PADRE dataset (see Dataset section above)
2. Extract to the `data/` directory
3. Edit `config.py` with your local data path:
```python
BEBOP_DATA_PATH = "C:/CS-6950/UAV_measurement_data-main/Parrot_Bebop_2"
SOLO_DATA_PATH = "C:/CS-6950/UAV_measurement_data-main/3DR_Solo"
```

### 3. Verify GPU Setup
```bash
python test_gpu.py
```

### 4. Start Training
```bash
# Train a specific model
python src/training/train_bebop_dwt.py

# Or use the main training script
python train.py --model B-DWT-A-16-20
```

## References
1. Puchalski et al. (2024) - PADRE: Propeller Anomaly Data Repository
2. Puchalski & Giernacki (2024) - Real-time UAV Fault Detection
3. Puchalski (2025) - Time-Frequency Signal Processing for UAV Fault Diagnosis

## License
This project is for academic purposes as part of CS Masters final project at Cal Poly Pomona.
