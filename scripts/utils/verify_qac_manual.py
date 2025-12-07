import json
import numpy as np
from pathlib import Path

# Load a few result files
results_dir = Path("C:/CS-6950/UAV_Fault_Detection/results/metrics")

# Test cases
test_models = [
    "S-NORM-AG-32-9_results.json",
    "B-DWT-AG-16-20_results.json", 
    "S-DWT-A-64-9_results.json"
]

print("="*80)
print("QAC/QACT MANUAL VERIFICATION")
print("="*80)

for model_file in test_models:
    filepath = results_dir / model_file
    
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Extract values
        accuracy = data['test_results']['accuracy']
        num_classes = data['model_config']['num_classes']
        inference_time_ms = data['test_results']['avg_inference_time_ms']
        stored_qac = data['test_results']['qac']
        stored_qact = data['test_results']['qact']
        
        # Calculate QAC manually
        calculated_qac = (accuracy ** 3.0) * np.sqrt(np.log(num_classes))
        
        # Calculate QACT manually
        if inference_time_ms > 0:
            numerator = np.log(num_classes)
            denominator = np.log(1 + inference_time_ms ** 2)
            calculated_qact = (accuracy ** 3.0) * np.sqrt(numerator / denominator)
        else:
            calculated_qact = 0.0
        
        # Compare
        qac_diff = abs(calculated_qac - stored_qac)
        qact_diff = abs(calculated_qact - stored_qact)
        
        print(f"\n{model_file}")
        print(f"{'':->80}")
        print(f"  Accuracy: {accuracy:.6f}")
        print(f"  Classes:  {num_classes}")
        print(f"  Time:     {inference_time_ms:.6f} ms")
        print(f"\n  QAC:")
        print(f"    Stored:     {stored_qac:.6f}")
        print(f"    Calculated: {calculated_qac:.6f}")
        print(f"    Difference: {qac_diff:.10f}  {'✓ MATCH' if qac_diff < 0.001 else '✗ MISMATCH'}")
        print(f"\n  QACT:")
        print(f"    Stored:     {stored_qact:.6f}")
        print(f"    Calculated: {calculated_qact:.6f}")
        print(f"    Difference: {qact_diff:.10f}  {'✓ MATCH' if qact_diff < 0.001 else '✗ MISMATCH'}")
        
    except FileNotFoundError:
        print(f"\n{model_file}: FILE NOT FOUND")
    except Exception as e:
        print(f"\n{model_file}: ERROR - {e}")

print("\n" + "="*80)
