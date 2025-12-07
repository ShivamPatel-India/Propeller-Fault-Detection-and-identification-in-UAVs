● Here's the detailed structure of the Parrot\_Bebop\_2 folder with README analysis and sample filenames:



&nbsp; ---

&nbsp; Parrot\_Bebop\_2 Directory Structure



&nbsp; Parrot\_Bebop\_2/

&nbsp; │

&nbsp; ├── Raw\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Bebop2\_16g\_1kdps\_raw\_0000.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_raw\_0001.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_raw\_0010.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_raw\_0020.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_raw\_0100.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_raw\_0200.csv

&nbsp; │   └── Bebop2\_16g\_1kdps\_raw\_2000.csv

&nbsp; │

&nbsp; │   📄 README Summary:

&nbsp; │   - File format: UAVname\_ACCELrange\_GYROrange\_raw\_ABCD.csv

&nbsp; │   - Contains raw IMU data in HEX format (48 bytes per line, 96 characters)

&nbsp; │   - 4 IMU sensors (A, B, C, D) each with ACCEL (x,y,z) + GYRO (x,y,z)

&nbsp; │   - Sampling rate: 500 Hz

&nbsp; │   - 86,016 lines = 172.032 seconds of data

&nbsp; │   - ABCD codes: 0=no fault, 1=chipped edge, 2=bent tip

&nbsp; │

&nbsp; ├── Normalized\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_0000.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_0001.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_0010.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_0020.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_0100.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_0200.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_normalized\_1000.csv

&nbsp; │   └── Bebop2\_16g\_1kdps\_normalized\_2000.csv

&nbsp; │

&nbsp; │   📄 README Summary:

&nbsp; │   - File format: UAVname\_ACCELrange\_GYROrange\_normalized\_ABCD.csv

&nbsp; │   - 24 variables per line: 4 IMUs × 6 axes (ax,ay,az,gx,gy,gz)

&nbsp; │   - Data normalized to range \[-1, +1]

&nbsp; │   - Sampling rate: 500 Hz

&nbsp; │   - 86,016 lines = 172.032 seconds

&nbsp; │   - ABCD codes: 0=no fault, 1=chipped edge, 2=bent tip

&nbsp; │

&nbsp; ├── Range\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Bebop2\_16g\_1kdps\_range\_0000.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_range\_0001.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_range\_0010.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_range\_0020.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_range\_0100.csv

&nbsp; │   ├── Bebop2\_16g\_1kdps\_range\_0200.csv

&nbsp; │   └── Bebop2\_16g\_1kdps\_range\_2000.csv

&nbsp; │

&nbsp; │   📄 README Summary:

&nbsp; │   - File format: UAVname\_ACCELrange\_GYRO\_range\_ABCD.csv

&nbsp; │   - 24 variables per line: 4 IMUs × 6 axes

&nbsp; │   - Data in physical units: \[g] for accelerometer, \[dps] for gyroscope

&nbsp; │   - Sampling rate: 500 Hz

&nbsp; │   - 86,016 lines = 172.032 seconds

&nbsp; │   - ABCD codes: 0=no fault, 1=chipped edge, 2=bent tip

&nbsp; │

&nbsp; ├── DWT\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Bebop\_DWT\_ACCEL\_XYZ\_16g\_16\_db4\_1\_22\_0000.csv

&nbsp; │   ├── Bebop\_DWT\_ACCEL\_XYZ\_16g\_16\_db4\_1\_22\_0001.csv

&nbsp; │   ├── Bebop\_DWT\_ACCEL\_XYZ\_16g\_16\_db4\_1\_22\_0010.csv

&nbsp; │   ├── Bebop\_DWT\_ACCEL\_XYZ\_16g\_16\_db4\_1\_22\_0020.csv

&nbsp; │   ├── Bebop\_DWT\_GYRO\_XYZ\_1kdps\_16\_db4\_1\_22\_0000.csv

&nbsp; │   ├── Bebop\_DWT\_GYRO\_XYZ\_1kdps\_16\_db4\_1\_22\_0001.csv

&nbsp; │   ├── Bebop\_DWT\_GYRO\_XYZ\_1kdps\_16\_db4\_1\_22\_0010.csv

&nbsp; │   └── Bebop\_DWT\_GYRO\_XYZ\_1kdps\_16\_db4\_1\_22\_0020.csv

&nbsp; │

&nbsp; │   📄 README Summary:

&nbsp; │   - File format: UAV\_DWT\_sensor\_axes\_sensorRange\_windowLength\_waveletType\_rangeStart\_rangeStop\_ABCD

&nbsp; │   - Contains Discrete Wavelet Transform features

&nbsp; │   - Wavelet type: db4 (Daubechies-4)

&nbsp; │   - Window length: 16

&nbsp; │   - ABCD codes: 0=no fault, 1=chipped edge, 2=bent tip

&nbsp; │

&nbsp; └── FFT\_data/

&nbsp;     ├── Readme.txt

&nbsp;     │

&nbsp;     ├── 128\_Hann\_16\_36/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   ├── Bebop2\_16g\_FFT\_ACCEL\_128\_Hann\_16\_36\_0000.csv

&nbsp;     │   ├── Bebop2\_16g\_FFT\_ACCEL\_128\_Hann\_16\_36\_0001.csv

&nbsp;     │   ├── Bebop2\_16g\_FFT\_ACCEL\_128\_Hann\_16\_36\_0010.csv

&nbsp;     │   ├── Bebop2\_1000dps\_FFT\_GYRO\_128\_Hann\_16\_36\_0000.csv

&nbsp;     │   ├── Bebop2\_1000dps\_FFT\_GYRO\_128\_Hann\_16\_36\_0001.csv

&nbsp;     │   └── Bebop2\_1000dps\_FFT\_GYRO\_128\_Hann\_16\_36\_0010.csv

&nbsp;     │

&nbsp;     │   📄 FFT Range: 58.6 Hz to 140.6 Hz

&nbsp;     │   📄 252 values per line (21 features × 12 axes)

&nbsp;     │   📄 337 lines per file

&nbsp;     │

&nbsp;     ├── 128\_Hann\_20\_52/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   ├── Bebop2\_16g\_FFT\_ACCEL\_128\_Hann\_20\_52\_0000.csv

&nbsp;     │   ├── Bebop2\_1000dps\_FFT\_GYRO\_128\_Hann\_20\_52\_0000.csv

&nbsp;     │   └── Bebop2\_1000dps\_FFT\_GYRO\_128\_Hann\_20\_52\_0010.csv

&nbsp;     │

&nbsp;     │   📄 FFT Range: 74.2 Hz to 203.1 Hz

&nbsp;     │   📄 Window: 128 samples, Hann window

&nbsp;     │

&nbsp;     ├── 128\_Blackman\_20\_39/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   ├── Bebop2\_16g\_FFT\_ACCEL\_128\_Blackman\_20\_39\_0000.csv

&nbsp;     │   ├── Bebop2\_1000dps\_FFT\_GYRO\_128\_Blackman\_20\_39\_0000.csv

&nbsp;     │   └── Bebop2\_1000dps\_FFT\_GYRO\_128\_Blackman\_20\_39\_0010.csv

&nbsp;     │

&nbsp;     │   📄 240 values per line (20 features × 12 axes)

&nbsp;     │   📄 Window: 128 samples, Blackman window

&nbsp;     │

&nbsp;     ├── 128\_Blackman\_25\_52/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   ├── Bebop2\_16g\_FFT\_ACCEL\_128\_Blackman\_25\_52\_0000.csv

&nbsp;     │   ├── Bebop2\_1000dps\_FFT\_GYRO\_128\_Blackman\_25\_52\_0000.csv

&nbsp;     │   └── Bebop2\_1000dps\_FFT\_GYRO\_128\_Blackman\_25\_52\_0010.csv

&nbsp;     │

&nbsp;     │   📄 Window: 128 samples, Blackman window

&nbsp;     │

&nbsp;     └── 256\_Hann\_40\_104/

&nbsp;         ├── Readme.txt

&nbsp;         ├── Bebop2\_16g\_FFT\_ACCEL\_256\_Hann\_40\_104\_0000.csv

&nbsp;         ├── Bebop2\_1000dps\_FFT\_GYRO\_256\_Hann\_40\_104\_0000.csv

&nbsp;         └── Bebop2\_1000dps\_FFT\_GYRO\_256\_Hann\_40\_104\_0010.csv



&nbsp;         📄 Window: 256 samples, Hann window

&nbsp;         📄 Higher resolution FFT analysis



&nbsp; ---

&nbsp; UAV Configuration (applies to all data)



&nbsp; Propeller Layout:

&nbsp;     C   A

&nbsp;      \\ /

&nbsp;      / \\

&nbsp;     D   B



&nbsp; ---

&nbsp; Fault Code System (ABCD in filenames)



&nbsp; Each position represents one propeller (A, B, C, D):

&nbsp; - 0 = No fault (healthy propeller)

&nbsp; - 1 = Chipped edge

&nbsp; - 2 = Bent tip



&nbsp; Examples:

&nbsp; - 0000 = All 4 propellers healthy

&nbsp; - 0001 = Propeller A has chipped edge, others healthy

&nbsp; - 0010 = Propeller A has bent tip, others healthy

&nbsp; - 0200 = Propeller B has bent tip, others healthy

&nbsp; - 2000 = Propeller D has bent tip, others healthy

&nbsp; - 1122 = Props A,B chipped; Props C,D bent



&nbsp; ---

&nbsp; Key Data Characteristics



&nbsp; - Sampling Rate: 500 Hz

&nbsp; - Data Duration: 86,016 samples = 172.032 seconds per file

&nbsp; - IMU Sensors: 4 sensors (A, B, C, D) positioned at each propeller

&nbsp; - Sensor Axes: 6 per IMU (3 accelerometer + 3 gyroscope)

&nbsp; - Total Channels: 24 (4 IMUs × 6 axes)



**\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_**



● Here's the detailed structure of the 3DR\_Solo folder with README analysis and sample filenames:



&nbsp; ---

&nbsp; 3DR\_Solo Directory Structure



&nbsp; 3DR\_Solo/

&nbsp; │

&nbsp; ├── Raw\_data/

&nbsp; │   ├── Readme.txt (empty)

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_0000.csv

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_0001.csv

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_0010.csv

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_0200.csv

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_0201.csv

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_0210.csv

&nbsp; │   ├── Solo\_IMU\_16g\_2kdps\_16bit\_2000.csv

&nbsp; │   └── Solo\_IMU\_16g\_2kdps\_16bit\_2001.csv

&nbsp; │

&nbsp; │   📄 Contains raw IMU sensor data

&nbsp; │   📄 Accelerometer range: ±16g

&nbsp; │   📄 Gyroscope range: ±2000 dps (2kdps)

&nbsp; │   📄 Resolution: 16-bit

&nbsp; │

&nbsp; ├── Normalized\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Normalized\_data\_ACCEL\_GYRO\_BAR.zip.001

&nbsp; │   ├── Normalized\_data\_ACCEL\_GYRO\_BAR.zip.002

&nbsp; │   ├── Normalized\_data\_ACCEL\_GYRO\_BAR.zip.003

&nbsp; │   ├── Normalized\_data\_MIC.zip.001

&nbsp; │   ├── Normalized\_data\_MIC.zip.002

&nbsp; │   │

&nbsp; │   ├── Normalized\_data\_ACCEL\_GYRO\_BAR/ (extracted)

&nbsp; │   │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_BAR\_16bit\_normalized\_0000.csv

&nbsp; │   │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_BAR\_16bit\_normalized\_0001.csv

&nbsp; │   │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_BAR\_16bit\_normalized\_0010.csv

&nbsp; │   │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_BAR\_16bit\_normalized\_0200.csv

&nbsp; │   │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_BAR\_16bit\_normalized\_0201.csv

&nbsp; │   │   └── Solo\_ACCEL\_16g\_GYRO\_2kdps\_BAR\_16bit\_normalized\_2000.csv

&nbsp; │   │

&nbsp; │   └── Normalized\_data\_MIC/ (extracted)

&nbsp; │       ├── Solo\_MIC\_48kHz\_normalized\_0000.csv

&nbsp; │       ├── Solo\_MIC\_48kHz\_normalized\_0001.csv

&nbsp; │       ├── Solo\_MIC\_48kHz\_normalized\_0010.csv

&nbsp; │       ├── Solo\_MIC\_48kHz\_normalized\_0200.csv

&nbsp; │       └── Solo\_MIC\_48kHz\_normalized\_2000.csv

&nbsp; │

&nbsp; │   📄 Normalized sensor data (values between -1 and +1)

&nbsp; │   📄 Includes IMU (ACCEL, GYRO), Barometer (BAR), and Microphone (MIC)

&nbsp; │   📄 Microphone sampling: 48 kHz

&nbsp; │

&nbsp; ├── Range\_data/

&nbsp; │   ├── Readme.txt (empty)

&nbsp; │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_range\_0000.csv

&nbsp; │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_range\_0001.csv

&nbsp; │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_range\_0010.csv

&nbsp; │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_range\_0200.csv

&nbsp; │   ├── Solo\_ACCEL\_16g\_GYRO\_2kdps\_range\_0201.csv

&nbsp; │   └── Solo\_ACCEL\_16g\_GYRO\_2kdps\_range\_2000.csv

&nbsp; │

&nbsp; │   📄 Range/statistical features from sensor data

&nbsp; │   📄 Data in physical units: \[g] for accel, \[dps] for gyro

&nbsp; │

&nbsp; ├── DWT\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Solo\_DWT\_ACCEL\_XYZ\_16g\_64\_db4\_1\_70\_0000.csv

&nbsp; │   ├── Solo\_DWT\_ACCEL\_XYZ\_16g\_64\_db4\_1\_70\_0001.csv

&nbsp; │   ├── Solo\_DWT\_ACCEL\_XYZ\_16g\_64\_db4\_1\_70\_0010.csv

&nbsp; │   ├── Solo\_DWT\_ACCEL\_XYZ\_16g\_64\_db4\_1\_70\_0200.csv

&nbsp; │   ├── Solo\_DWT\_ACCEL\_XYZ\_16g\_64\_db4\_1\_70\_2000.csv

&nbsp; │   ├── Solo\_DWT\_GYRO\_XYZ\_2kdps\_16\_db4\_1\_22\_0000.csv

&nbsp; │   ├── Solo\_DWT\_GYRO\_XYZ\_2kdps\_16\_db4\_1\_22\_0001.csv

&nbsp; │   ├── Solo\_DWT\_GYRO\_XYZ\_2kdps\_16\_db4\_1\_22\_0010.csv

&nbsp; │   └── Solo\_DWT\_GYRO\_XYZ\_2kdps\_16\_db4\_1\_22\_0200.csv

&nbsp; │

&nbsp; │   📄 README: Discrete Wavelet Transform features

&nbsp; │   📄 File format: UAV\_DWT\_sensor\_axes\_sensorRange\_windowLength\_waveletType\_rangeStart\_rangeStop\_ABCD

&nbsp; │   📄 Wavelet type: db4 (Daubechies-4)

&nbsp; │   📄 Window lengths: 64 (ACCEL), 16 (GYRO)

&nbsp; │

&nbsp; ├── EMD\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80.zip.001

&nbsp; │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80.zip.002

&nbsp; │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80.zip.003

&nbsp; │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80.zip.004

&nbsp; │   ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80.zip.001

&nbsp; │   ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80.zip.002

&nbsp; │   ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80.zip.003

&nbsp; │   ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80.zip.004

&nbsp; │   │

&nbsp; │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80/ (extracted)

&nbsp; │   │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80\_0000.csv

&nbsp; │   │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80\_0001.csv

&nbsp; │   │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80\_0010.csv

&nbsp; │   │   ├── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80\_0200.csv

&nbsp; │   │   └── Solo\_EMD\_ACCEL\_XYZ\_16g\_16\_m5\_1\_80\_2000.csv

&nbsp; │   │

&nbsp; │   └── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80/ (extracted)

&nbsp; │       ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80\_0000.csv

&nbsp; │       ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80\_0001.csv

&nbsp; │       ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80\_0010.csv

&nbsp; │       ├── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80\_0200.csv

&nbsp; │       └── Solo\_EMD\_GYRO\_XYZ\_2kdps\_16\_m5\_1\_80\_2000.csv

&nbsp; │

&nbsp; │   📄 README: Empirical Mode Decomposition features

&nbsp; │   📄 File format: UAV\_EMD\_sensor\_axes\_sensorRange\_windowLength\_numberOfEmdDistributionParts\_rangeStart\_rangeStop\_ABCD

&nbsp; │   📄 Window length: 16

&nbsp; │   📄 EMD parts: m5 (5 distribution parts)

&nbsp; │   📄 Range: 1 to 80

&nbsp; │

&nbsp; ├── HHT\_data/

&nbsp; │   ├── Readme.txt

&nbsp; │   ├── Solo\_HHT\_ACCEL\_XYZ\_16g\_16\_m4\_1\_64\_0000.csv

&nbsp; │   ├── Solo\_HHT\_ACCEL\_XYZ\_16g\_16\_m4\_1\_64\_0001.csv

&nbsp; │   ├── Solo\_HHT\_ACCEL\_XYZ\_16g\_16\_m4\_1\_64\_0010.csv

&nbsp; │   ├── Solo\_HHT\_ACCEL\_XYZ\_16g\_16\_m4\_1\_64\_0200.csv

&nbsp; │   ├── Solo\_HHT\_ACCEL\_XYZ\_16g\_16\_m4\_1\_64\_2000.csv

&nbsp; │   ├── Solo\_HHT\_GYRO\_XYZ\_2kdps\_16\_m4\_1\_64\_0000.csv

&nbsp; │   ├── Solo\_HHT\_GYRO\_XYZ\_2kdps\_16\_m4\_1\_64\_0001.csv

&nbsp; │   ├── Solo\_HHT\_GYRO\_XYZ\_2kdps\_16\_m4\_1\_64\_0010.csv

&nbsp; │   ├── Solo\_HHT\_GYRO\_XYZ\_2kdps\_16\_m4\_1\_64\_0200.csv

&nbsp; │   └── Solo\_HHT\_GYRO\_XYZ\_2kdps\_16\_m4\_1\_64\_2000.csv

&nbsp; │

&nbsp; │   📄 README: Hilbert-Huang Transform features

&nbsp; │   📄 File format: UAV\_HHT\_sensor\_axes\_sensorRange\_windowLength\_numberOfEmdDistributionParts\_rangeStart\_rangeStop\_ABCD

&nbsp; │   📄 Window length: 16

&nbsp; │   📄 EMD parts: m4 (4 distribution parts)

&nbsp; │   📄 Range: 1 to 64

&nbsp; │

&nbsp; └── FFT\_data/

&nbsp;     ├── Readme.md (empty)

&nbsp;     │

&nbsp;     ├── 4\_noWindow\_1\_3/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_X\_16g\_4\_noWindow\_1\_3\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_Y\_16g\_4\_noWindow\_1\_3\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_Z\_16g\_4\_noWindow\_1\_3\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_GYRO\_X\_2kdps\_4\_noWindow\_1\_3\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_GYRO\_Y\_2kdps\_4\_noWindow\_1\_3\_0000.csv

&nbsp;     │   └── Solo\_FFT\_GYRO\_Z\_2kdps\_4\_noWindow\_1\_3\_0000.csv

&nbsp;     │

&nbsp;     │   📄 Window: 4 samples, no windowing function

&nbsp;     │   📄 Individual axes (X, Y, Z) for ACCEL and GYRO

&nbsp;     │

&nbsp;     ├── 8\_noWindow\_1\_5/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_X\_16g\_8\_noWindow\_1\_5\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_GYRO\_X\_2kdps\_8\_noWindow\_1\_5\_0000.csv

&nbsp;     │   └── Solo\_FFT\_GYRO\_Z\_2kdps\_8\_noWindow\_1\_5\_0000.csv

&nbsp;     │

&nbsp;     │   📄 Window: 8 samples, no windowing function

&nbsp;     │

&nbsp;     ├── 16\_noWindow\_1\_9/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_X\_16g\_16\_noWindow\_1\_9\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_Y\_16g\_16\_noWindow\_1\_9\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_Z\_16g\_16\_noWindow\_1\_9\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_GYRO\_X\_2kdps\_16\_noWindow\_1\_9\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_GYRO\_Y\_2kdps\_16\_noWindow\_1\_9\_0000.csv

&nbsp;     │   └── Solo\_FFT\_GYRO\_Z\_2kdps\_16\_noWindow\_1\_9\_0000.csv

&nbsp;     │

&nbsp;     │   📄 Window: 16 samples, no windowing function

&nbsp;     │

&nbsp;     ├── 32\_Hann\_1\_17/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_16g\_32\_Hann\_1\_17\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_16g\_32\_Hann\_1\_17\_0001.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_16g\_32\_Hann\_1\_17\_0010.csv

&nbsp;     │   ├── Solo\_FFT\_GYRO\_XYZ\_2kdps\_32\_Hann\_1\_17\_0000.csv

&nbsp;     │   └── Solo\_FFT\_GYRO\_XYZ\_2kdps\_32\_Hann\_1\_17\_0010.csv

&nbsp;     │

&nbsp;     │   📄 Window: 32 samples, Hann window

&nbsp;     │   📄 Combined XYZ axes

&nbsp;     │

&nbsp;     ├── 64\_Hann\_1\_33/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_64\_Hann\_1\_33\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_64\_Hann\_1\_33\_0001.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_64\_Hann\_1\_33\_0010.csv

&nbsp;     │   └── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_64\_Hann\_1\_33\_0200.csv

&nbsp;     │

&nbsp;     │   📄 Window: 64 samples, Hann window

&nbsp;     │   📄 Combined ACCEL + GYRO + Barometer (BAR)

&nbsp;     │

&nbsp;     ├── 128\_Hann\_1\_65/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_128\_Hann\_1\_65\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_128\_Hann\_1\_65\_0001.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_128\_Hann\_1\_65\_0010.csv

&nbsp;     │   └── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_BAR\_16g\_2kdps\_16bit\_128\_Hann\_1\_65\_0200.csv

&nbsp;     │

&nbsp;     │   📄 Window: 128 samples, Hann window

&nbsp;     │   📄 Combined ACCEL + GYRO + Barometer

&nbsp;     │

&nbsp;     ├── 256\_Hann\_1\_129/

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_16g\_2kdps\_256\_Hann\_1\_129\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_16g\_2kdps\_256\_Hann\_1\_129\_0001.csv

&nbsp;     │   ├── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_16g\_2kdps\_256\_Hann\_1\_129\_0010.csv

&nbsp;     │   └── Solo\_FFT\_ACCEL\_XYZ\_GYRO\_XYZ\_16g\_2kdps\_256\_Hann\_1\_129\_0200.csv

&nbsp;     │

&nbsp;     │   📄 Window: 256 samples, Hann window

&nbsp;     │   📄 Combined ACCEL + GYRO (no BAR)

&nbsp;     │

&nbsp;     ├── 2048\_Hann\_1\_1025/

&nbsp;     │   ├── Solo\_FFT\_BAR\_16bit\_2048\_Hann\_1\_1025\_0000.csv

&nbsp;     │   ├── Solo\_FFT\_BAR\_16bit\_2048\_Hann\_1\_1025\_0001.csv

&nbsp;     │   ├── Solo\_FFT\_BAR\_16bit\_2048\_Hann\_1\_1025\_0010.csv

&nbsp;     │   └── Solo\_FFT\_BAR\_16bit\_2048\_Hann\_1\_1025\_0200.csv

&nbsp;     │

&nbsp;     │   📄 Window: 2048 samples, Hann window

&nbsp;     │   📄 Barometer (BAR) only - high resolution

&nbsp;     │

&nbsp;     ├── MIC\_128\_Hann\_1\_65/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   ├── Solo\_FFT\_MIC\_128\_Hann\_1\_65.zip.001

&nbsp;     │   ├── Solo\_FFT\_MIC\_128\_Hann\_1\_65.zip.002

&nbsp;     │   └── Solo\_FFT\_MIC\_128\_Hann\_1\_65/ (extracted)

&nbsp;     │       ├── Solo\_FFT\_MIC\_128\_Hann\_1\_65\_0000.csv

&nbsp;     │       ├── Solo\_FFT\_MIC\_128\_Hann\_1\_65\_0001.csv

&nbsp;     │       ├── Solo\_FFT\_MIC\_128\_Hann\_1\_65\_0010.csv

&nbsp;     │       └── Solo\_FFT\_MIC\_128\_Hann\_1\_65\_0200.csv

&nbsp;     │

&nbsp;     │   📄 Microphone FFT: 128 samples, Hann window

&nbsp;     │

&nbsp;     ├── MIC\_256\_Hann\_1\_129/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   └── Solo\_FFT\_MIC\_256\_Hann\_1\_129/ (extracted)

&nbsp;     │       ├── Solo\_FFT\_MIC\_256\_Hann\_1\_129\_0000.csv

&nbsp;     │       ├── Solo\_FFT\_MIC\_256\_Hann\_1\_129\_0001.csv

&nbsp;     │       └── Solo\_FFT\_MIC\_256\_Hann\_1\_129\_0010.csv

&nbsp;     │

&nbsp;     │   📄 Microphone FFT: 256 samples, Hann window

&nbsp;     │

&nbsp;     ├── MIC\_512\_Hann\_1\_257/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   └── Solo\_FFT\_MIC\_512\_Hann\_1\_257/ (extracted)

&nbsp;     │       ├── Solo\_FFT\_MIC\_512\_Hann\_1\_257\_0000.csv

&nbsp;     │       ├── Solo\_FFT\_MIC\_512\_Hann\_1\_257\_0001.csv

&nbsp;     │       └── Solo\_FFT\_MIC\_512\_Hann\_1\_257\_0010.csv

&nbsp;     │

&nbsp;     │   📄 Microphone FFT: 512 samples, Hann window

&nbsp;     │

&nbsp;     ├── MIC\_1024\_Hann\_1\_513/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   └── Solo\_FFT\_MIC\_1024\_Hann\_1\_513/ (extracted)

&nbsp;     │       ├── Solo\_FFT\_MIC\_1024\_Hann\_1\_513\_0000.csv

&nbsp;     │       ├── Solo\_FFT\_MIC\_1024\_Hann\_1\_513\_0001.csv

&nbsp;     │       └── Solo\_FFT\_MIC\_1024\_Hann\_1\_513\_0010.csv

&nbsp;     │

&nbsp;     │   📄 Microphone FFT: 1024 samples, Hann window

&nbsp;     │

&nbsp;     ├── MIC\_2048\_Hann\_1\_1025/

&nbsp;     │   ├── Readme.txt

&nbsp;     │   └── Solo\_FFT\_MIC\_2048\_Hann\_1\_1025/ (extracted)

&nbsp;     │       ├── Solo\_FFT\_MIC\_2048\_Hann\_1\_1025\_0000.csv

&nbsp;     │       ├── Solo\_FFT\_MIC\_2048\_Hann\_1\_1025\_0001.csv

&nbsp;     │       └── Solo\_FFT\_MIC\_2048\_Hann\_1\_1025\_0010.csv

&nbsp;     │

&nbsp;     │   📄 Microphone FFT: 2048 samples, Hann window

&nbsp;     │

&nbsp;     └── MIC\_4096\_Hann\_1\_2049/

&nbsp;         ├── Readme.txt

&nbsp;         └── Solo\_FFT\_MIC\_4096\_Hann\_1\_2049/ (extracted)

&nbsp;             ├── Solo\_FFT\_MIC\_4096\_Hann\_1\_2049\_0000.csv

&nbsp;             ├── Solo\_FFT\_MIC\_4096\_Hann\_1\_2049\_0001.csv

&nbsp;             └── Solo\_FFT\_MIC\_4096\_Hann\_1\_2049\_0010.csv



&nbsp;         📄 Microphone FFT: 4096 samples, Hann window (highest resolution)



&nbsp; ---

&nbsp; Fault Code System (ABCD in filenames)



&nbsp; Same as Parrot\_Bebop\_2:

&nbsp; - 0 = No fault (healthy propeller)

&nbsp; - 1 = Chipped edge

&nbsp; - 2 = Bent tip



&nbsp; Examples:

&nbsp; - 0000 = All 4 propellers healthy

&nbsp; - 0001 = Propeller A has chipped edge

&nbsp; - 0010 = Propeller A has bent tip

&nbsp; - 0200 = Propeller B has bent tip

&nbsp; - 2000 = Propeller D has bent tip



&nbsp; ---

&nbsp; Key Data Characteristics



&nbsp; Sensors:

&nbsp; - IMU: 4 sensors (one per propeller)

&nbsp; - Accelerometer Range: ±16g

&nbsp; - Gyroscope Range: ±2000 dps (2kdps)

&nbsp; - Barometer: 16-bit resolution

&nbsp; - Microphone: 48 kHz sampling rate



&nbsp; Signal Processing Features:

&nbsp; - FFT: Various window sizes (4, 8, 16, 32, 64, 128, 256, 2048, 4096)

&nbsp; - Window Types: Hann, no window (rectangular)

&nbsp; - DWT: Daubechies-4 (db4) wavelet

&nbsp; - EMD: 5 distribution parts (m5)

&nbsp; - HHT: 4 distribution parts (m4)



&nbsp; Unique to 3DR\_Solo:

&nbsp; - Microphone (MIC) data with multiple FFT resolutions

&nbsp; - Barometer (BAR) data included in many FFT configurations

&nbsp; - HHT (Hilbert-Huang Transform) features

