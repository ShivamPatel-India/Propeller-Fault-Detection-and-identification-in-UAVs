import json
import numpy as np
from pathlib import Path
import glob

print("="*90)
print("COMPREHENSIVE QAC/QACT VERIFICATION - ALL 13 MODELS")
print("="*90)

results_dir = Path("C:/CS-6950/UAV_Fault_Detection/results/metrics")
result_files = sorted(glob.glob(str(results_dir / "*_results.json")))

if not result_files:
    print("ERROR: No result files found!")
    exit(1)

print(f"\nFound {len(result_files)} result files\n")

all_pass = True
errors = []

for filepath in result_files:
    filepath = Path(filepath)
    model_name = filepath.stem.replace("_results", "")
    
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Extract values
        accuracy = data['test_results']['accuracy']
        num_classes = data['model_config']['num_classes']
        inference_time_ms = data['test_results']['avg_inference_time_ms']
        stored_qac = data['test_results']['qac']
        stored_qact = data['test_results']['qact']
        
        # Calculate QAC
        calculated_qac = (accuracy ** 3.0) * np.sqrt(np.log(num_classes))
        
        # Calculate QACT
        if inference_time_ms > 0:
            numerator = np.log(num_classes)
            denominator = np.log(1 + inference_time_ms ** 2)
            calculated_qact = (accuracy ** 3.0) * np.sqrt(numerator / denominator)
        else:
            calculated_qact = 0.0
        
        # Compare with tolerance
        qac_diff = abs(calculated_qac - stored_qac)
        qact_diff = abs(calculated_qact - stored_qact)
        
        qac_match = qac_diff < 0.001
        qact_match = qact_diff < 1.0  # Larger tolerance for QACT due to large values
        
        # Display
        status = "✓" if (qac_match and qact_match) else "✗"
        print(f"{status} {model_name:<20} | QAC: {qac_diff:.6f} | QACT: {qact_diff:.6f}")
        
        if not (qac_match and qact_match):
            all_pass = False
            errors.append({
                'model': model_name,
                'qac_diff': qac_diff,
                'qact_diff': qact_diff,
                'stored_qac': stored_qac,
                'calc_qac': calculated_qac,
                'stored_qact': stored_qact,
                'calc_qact': calculated_qact
            })
            
    except Exception as e:
        print(f"✗ {model_name:<20} | ERROR: {e}")
        all_pass = False

print("\n" + "="*90)

if all_pass:
    print("✓ ALL QAC/QACT VALUES VERIFIED CORRECT!")
else:
    print("✗ VERIFICATION FAILED - Discrepancies found:")
    print("\nDetailed errors:")
    for err in errors:
        print(f"\n{err['model']}:")
        print(f"  QAC:  stored={err['stored_qac']:.6f}, calculated={err['calc_qac']:.6f}, diff={err['qac_diff']:.6f}")
        print(f"  QACT: stored={err['stored_qact']:.6f}, calculated={err['calc_qact']:.6f}, diff={err['qact_diff']:.6f}")

print("="*90)
