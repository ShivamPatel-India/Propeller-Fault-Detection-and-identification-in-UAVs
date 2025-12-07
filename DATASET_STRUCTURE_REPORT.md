# UAV FAULT DETECTION - DATASET STRUCTURE ANALYSIS REPORT

## 1. CSV FILE INVENTORY

### 3DR Solo
- **Total CSV files:** 369
- **Preprocessing types:**
  - DWT: 18 files
  - FFT: 270 files
  - EMD: 18 files
  - Normalized: 18 files (with 9 subdirectory versions)

### Parrot Bebop 2
- **Total CSV files:** 300
- **Preprocessing types:**
  - DWT: 40 files
  - FFT: 200 files
  - EMD: 0 files (not available for Bebop)
  - Normalized: 20 files (with 20 subdirectory versions)

---

## 2. DATA STRUCTURE BY PREPROCESSING TYPE

### DWT (Discrete Wavelet Transform)

**Solo Example:** `Solo_DWT_ACCEL_XYZ_16g_64_db4_1_70_0000.csv`
- **Rows:** 1,343 samples per file
- **Columns:** 840 features (wavelet coefficients)
- **No header row** - pure numerical data
- **Sensors:** Accelerometer XYZ
- **Window size:** 64
- **Wavelet:** db4 (Daubechies 4)

**Bebop Example:** `Bebop_DWT_ACCEL_XYZ_16g_16_db4_1_22_0000.csv`
- **Rows:** 5,119 samples per file
- **Columns:** 264 features (wavelet coefficients)
- **No header row** - pure numerical data
- **Sensors:** Accelerometer XYZ
- **Window size:** 16
- **Wavelet:** db4 (Daubechies 4)

**Column Representation:**
- Each column represents a wavelet coefficient
- Columns contain decomposed frequency/time domain features
- Values are normalized floating-point numbers

---

### FFT (Fast Fourier Transform)

**Solo Example:** `Solo_FFT_ACCEL_XYZ_GYRO_XYZ_BAR_16g_2kdps_16bit_64_Hann_1_33_0000.csv`
- **Rows:** 1,343 samples per file
- **Columns:** 924 features (frequency bins)
- **No header row** - pure numerical data
- **Sensors:** Accelerometer XYZ + Gyroscope XYZ + Barometer
- **Window size:** 64
- **Window function:** Hann

**Bebop Example:** `Bebop2_16g_FFT_ACCEL_128_Hann_20_52_0000.csv`
- **Rows:** 336 samples per file
- **Columns:** 396 features (frequency bins)
- **No header row** - pure numerical data
- **Sensors:** Accelerometer only
- **Window size:** 128
- **Window function:** Hann or Blackman

**Column Representation:**
- Each column represents a frequency bin
- Columns contain magnitude of FFT coefficients
- Values are very small floating-point numbers (frequency amplitudes)

---

### EMD (Empirical Mode Decomposition)

**Solo Example:** `Solo_EMD_ACCEL_XYZ_16g_16_m5_1_80_0000.csv`
- **Rows:** 5,375 samples per file
- **Columns:** 960 features (IMF components)
- **No header row** - pure numerical data
- **Sensors:** Accelerometer XYZ
- **Window size:** 16
- **Max modes:** 5

**Bebop:** EMD preprocessing NOT available

**Column Representation:**
- Each column represents Intrinsic Mode Function (IMF) coefficients
- Decomposed oscillatory modes at different scales
- Values are normalized floating-point numbers

---

### Normalized (Raw Sensor Data)

**Solo Example:** `Solo_ACCEL_16g_GYRO_2kdps_BAR_16bit_normalized_0000.csv`
- **Rows:** 86,016 samples per file
- **Columns:** 28 features
- **HAS header row** with descriptive column names
- **Sensors:** Accelerometer + Gyroscope + Barometer
- **Window size:** 32 (typical)

**Column Names:**
```
A_aX, A_aY, A_aZ, A_gX, A_gY, A_gZ
B_aX, B_aY, B_aZ, B_gX, B_gY, B_gZ
C_aX, C_aY, C_aZ, C_gX, C_gY, C_gZ
D_aX, D_aY, D_aZ, D_gX, D_gY, D_gZ
A_bar, B_bar, C_bar, D_bar
```

**Bebop Example:** `Bebop2_16g_1kdps_normalized_0000.csv`
- **Rows:** 86,016 samples per file
- **Columns:** 24 features (no barometer)
- **HAS header row** with descriptive column names
- **Sensors:** Accelerometer + Gyroscope only

**Column Names:**
```
A_aX, A_aY, A_aZ, A_gX, A_gY, A_gZ
B_aX, B_aY, B_aZ, B_gX, B_gY, B_gZ
C_aX, C_aY, C_aZ, C_gX, C_gY, C_gZ
D_aX, D_aY, D_aZ, D_gX, D_gY, D_gZ
```

**Column Representation:**
- `A`, `B`, `C`, `D` = 4 rotors/motors
- `aX, aY, aZ` = Accelerometer X, Y, Z axes
- `gX, gY, gZ` = Gyroscope X, Y, Z axes
- `bar` = Barometer reading (Solo only)

---

## 3. SUMMARY TABLE

| Preprocessing | Platform | Rows   | Columns | Header? | Label Storage        | Example Columns                    |
|---------------|----------|--------|---------|---------|----------------------|------------------------------------|
| DWT           | Solo     | 1,343  | 840     | No      | Filename (4-digit)   | Wavelet coefficients               |
| DWT           | Bebop    | 5,119  | 264     | No      | Filename (4-digit)   | Wavelet coefficients               |
| FFT           | Solo     | 1,343  | 924     | No      | Filename (4-digit)   | Frequency bins                     |
| FFT           | Bebop    | 336    | 396     | No      | Filename (4-digit)   | Frequency bins                     |
| EMD           | Solo     | 5,375  | 960     | No      | Filename (4-digit)   | IMF coefficients                   |
| EMD           | Bebop    | N/A    | N/A     | N/A     | N/A                  | N/A                                |
| Normalized    | Solo     | 86,016 | 28      | Yes     | Filename (4-digit)   | A_aX, A_gY, D_bar, etc.            |
| Normalized    | Bebop    | 86,016 | 24      | Yes     | Filename (4-digit)   | A_aX, A_gY, D_gZ, etc.             |

---

## 4. FAULT LABELS

### Label Encoding Scheme

**Labels are encoded in the FILENAME (last 4 digits before .csv)**

Format: `_{XXXX}.csv` where each digit represents a motor/rotor fault level:
- **Position 1:** Motor 1 fault level
- **Position 2:** Motor 2 fault level
- **Position 3:** Motor 3 fault level
- **Position 4:** Motor 4 fault level

**Fault Levels:**
- `0` = No fault (healthy)
- `1` = Partial fault
- `2` = Complete failure

### 3DR Solo Labels (9 classes)

```
0000 = Healthy (no faults)
0001 = Motor 4 partial fault
0010 = Motor 3 partial fault
0200 = Motor 2 complete failure
0201 = Motor 2 complete failure + Motor 4 partial fault
0210 = Motor 2 complete failure + Motor 3 partial fault
2000 = Motor 1 complete failure
2001 = Motor 1 complete failure + Motor 4 partial fault
2010 = Motor 1 complete failure + Motor 3 partial fault
```

**Distribution:** 41 files per class (perfectly balanced)

### Parrot Bebop 2 Labels (20 classes)

```
0000 = Healthy
0001 = Motor 4 partial fault
0002 = Motor 4 complete failure
0010 = Motor 3 partial fault
0020 = Motor 3 complete failure
0022 = Motor 3 + Motor 4 complete failures
0100 = Motor 2 partial fault
0102 = Motor 2 partial + Motor 4 complete
0120 = Motor 2 partial + Motor 3 complete
0122 = Motor 2 partial + Motors 3,4 complete
0200 = Motor 2 complete failure
1000 = Motor 1 partial fault
1002 = Motor 1 partial + Motor 4 complete
1020 = Motor 1 partial + Motor 3 complete
1022 = Motor 1 partial + Motors 3,4 complete
1100 = Motors 1,2 partial faults
1102 = Motors 1,2 partial + Motor 4 complete
1120 = Motors 1,2 partial + Motor 3 complete
1122 = Motors 1,2 partial + Motors 3,4 complete
2000 = Motor 1 complete failure
```

**Distribution:** 15 files per class (perfectly balanced)

---

## 5. IMPORTANT OBSERVATIONS

### Data Characteristics

1. **Two label storage methods:**
   - **Preprocessed data (DWT/FFT/EMD):** No headers, labels in filename
   - **Normalized data:** Has headers, labels in filename

2. **Class balance:**
   - Both platforms have perfectly balanced classes
   - Solo: 41 files per class × 9 classes = 369 files
   - Bebop: 15 files per class × 20 classes = 300 files

3. **Sensor differences:**
   - **Solo:** Accelerometer + Gyroscope + Barometer (28 features)
   - **Bebop:** Accelerometer + Gyroscope only (24 features)

4. **Different complexity:**
   - **Solo:** Simpler fault patterns (9 classes) with fewer fault combinations
   - **Bebop:** More complex fault patterns (20 classes) with more combinations

5. **Preprocessing reduces dimensionality:**
   - Normalized: 86,016 samples → 24-28 features
   - DWT: 1,343-5,119 samples → 264-840 features
   - FFT: 336-1,343 samples → 396-924 features
   - EMD: 5,375 samples → 960 features

6. **Feature engineering variations:**
   - **DWT:** Time-frequency localization using wavelets
   - **FFT:** Pure frequency domain representation
   - **EMD:** Adaptive decomposition into oscillatory modes
   - **Normalized:** Raw time-domain sensor readings

### Critical Implementation Notes

1. **Reading preprocessed files:**
   ```python
   # DWT, FFT, EMD files have NO headers
   df = pd.read_csv(filename, header=None)
   label = extract_label_from_filename(filename)
   ```

2. **Reading normalized files:**
   ```python
   # Normalized files HAVE headers
   df = pd.read_csv(filename)  # header=0 is default
   label = extract_label_from_filename(filename)
   ```

3. **Label extraction:**
   ```python
   import re
   def extract_label_from_filename(filepath):
       match = re.search(r'_(\d{4})\.csv$', filepath)
       return match.group(1) if match else None
   ```

4. **Multi-rotor sensor mapping:**
   - 4 rotors × 6 sensor axes (3 accel + 3 gyro) = 24 features (Bebop)
   - 4 rotors × 6 sensor axes + 4 barometer readings = 28 features (Solo)

---

## 6. RECOMMENDED DATA LOADING STRATEGY

```python
import pandas as pd
import re
from pathlib import Path

def load_uav_data(filepath):
    """
    Load UAV fault detection data with automatic format detection
    """
    filename = Path(filepath).name

    # Extract label from filename
    match = re.search(r'_(\d{4})\.csv$', filename)
    label = match.group(1) if match else None

    # Detect if file has headers (normalized data)
    has_headers = 'ormalized' in filepath

    if has_headers:
        df = pd.read_csv(filepath)
    else:
        df = pd.read_csv(filepath, header=None)

    return df, label
```

---

## CONCLUSION

The dataset is **well-organized and balanced** with:
- Multiple preprocessing techniques for feature extraction
- Balanced class distributions for both platforms
- Clear labeling scheme embedded in filenames
- Comprehensive sensor coverage (accel + gyro + barometer)
- Multiple fault severity levels (0, 1, 2)

**Key difference:** Solo has 9 simpler fault patterns vs Bebop's 20 more complex fault combinations.
