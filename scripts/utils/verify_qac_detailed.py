import json
import numpy as np
from pathlib import Path

print("="*90)
print("DETAILED QAC/QACT CALCULATION WALKTHROUGH")
print("="*90)

# Use champion model for demonstration
model_file = "S-NORM-AG-32-9_results.json"
filepath = Path(f"C:/CS-6950/UAV_Fault_Detection/results/metrics/{model_file}")

with open(filepath, 'r') as f:
    data = json.load(f)

accuracy = data['test_results']['accuracy']
num_classes = data['model_config']['num_classes']
inference_time_ms = data['test_results']['avg_inference_time_ms']
stored_qac = data['test_results']['qac']
stored_qact = data['test_results']['qact']

print(f"\nModel: {model_file.replace('_results.json', '')}")
print(f"\nInput Values:")
print(f"  A (Accuracy)       = {accuracy}")
print(f"  C (Num Classes)    = {num_classes}")
print(f"  T (Inference Time) = {inference_time_ms} ms")
print(f"  α (Alpha)          = 3.0")

print("\n" + "─"*90)
print("QAC CALCULATION")
print("─"*90)
print("\nFormula: QAC = A^α × √(ln(C))")
print(f"         QAC = A^3 × √(ln(C))")

print(f"\nStep 1: Calculate A^3")
a_cubed = accuracy ** 3.0
print(f"        {accuracy}^3 = {a_cubed}")

print(f"\nStep 2: Calculate ln(C)")
ln_c = np.log(num_classes)
print(f"        ln({num_classes}) = {ln_c}")

print(f"\nStep 3: Calculate √(ln(C))")
sqrt_ln_c = np.sqrt(ln_c)
print(f"        √({ln_c}) = {sqrt_ln_c}")

print(f"\nStep 4: Calculate QAC")
calculated_qac = a_cubed * sqrt_ln_c
print(f"        {a_cubed} × {sqrt_ln_c} = {calculated_qac}")

print(f"\nStored QAC:     {stored_qac}")
print(f"Calculated QAC: {calculated_qac}")
print(f"Difference:     {abs(calculated_qac - stored_qac)}")
print(f"Status:         {'✓ MATCH' if abs(calculated_qac - stored_qac) < 0.001 else '✗ MISMATCH'}")

print("\n" + "─"*90)
print("QACT CALCULATION")
print("─"*90)
print("\nFormula: QACT = A^α × √[ln(C) / ln(1 + τ²)]")
print(f"         where τ = T (processing time in ms)")

print(f"\nStep 1: Calculate τ² (tau squared)")
tau_squared = inference_time_ms ** 2
print(f"        {inference_time_ms}² = {tau_squared}")

print(f"\nStep 2: Calculate 1 + τ²")
one_plus_tau_sq = 1 + tau_squared
print(f"        1 + {tau_squared} = {one_plus_tau_sq}")

print(f"\nStep 3: Calculate ln(1 + τ²)")
ln_denominator = np.log(one_plus_tau_sq)
print(f"        ln({one_plus_tau_sq}) = {ln_denominator}")

print(f"\nStep 4: Calculate ln(C) / ln(1 + τ²)")
ratio = ln_c / ln_denominator
print(f"        {ln_c} / {ln_denominator} = {ratio}")

print(f"\nStep 5: Calculate √[ln(C) / ln(1 + τ²)]")
sqrt_ratio = np.sqrt(ratio)
print(f"        √({ratio}) = {sqrt_ratio}")

print(f"\nStep 6: Calculate QACT")
calculated_qact = a_cubed * sqrt_ratio
print(f"        {a_cubed} × {sqrt_ratio} = {calculated_qact}")

print(f"\nStored QACT:     {stored_qact}")
print(f"Calculated QACT: {calculated_qact}")
print(f"Difference:      {abs(calculated_qact - stored_qact)}")
print(f"Status:          {'✓ MATCH' if abs(calculated_qact - stored_qact) < 1.0 else '✗ MISMATCH'}")

print("\n" + "="*90)
