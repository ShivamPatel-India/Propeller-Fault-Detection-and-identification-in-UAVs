"""
Detailed per-class error analysis for trained models
Shows which fault classes are most/least accurate
"""
import json
import numpy as np
import argparse
from pathlib import Path

def analyze_model_results(model_name, results_dir='results/metrics'):
    """Analyze detailed per-class performance"""
    
    # Load results
    results_file = Path(results_dir) / f"{model_name}_results.json"
    
    if not results_file.exists():
        print(f"❌ Results file not found: {results_file}")
        return
    
    with open(results_file, 'r') as f:
        results = json.load(f)
    
    conf_matrix = np.array(results['test_results']['confusion_matrix'])
    num_classes = results['test_results']['num_classes']
    
    # Fault code mapping (from config)
    fault_codes = {
        0: '0000 (All healthy)',
        1: '0001 (A chipped 1cm)',
        2: '0010 (A bent tip)',
        3: '0100 (B chipped 1cm)',
        4: '0200 (B bent tip)',
        5: '1000 (D chipped 1cm)',
        6: '2000 (D bent tip 2cm)',
        7: '0020 (C bent tip)',
        8: '0002 (D bent tip)',
        9: '1100 (A+B chipped)',
        10: '1020 (A chipped, C bent)',
        11: '1002 (A+D chipped)',
        12: '0120 (B chipped, C bent)',
        13: '0102 (B+D chipped)',
        14: '0022 (C+D bent)',
        15: '1120 (A+B chipped, C bent)',
        16: '1102 (A+B+D chipped)',
        17: '1022 (A chipped, C+D bent)',
        18: '0122 (B chipped, C+D bent)',
        19: '1122 (All faulty)'
    }
    
    print("=" * 90)
    print(f"DETAILED ERROR ANALYSIS: {model_name}")
    print("=" * 90)
    
    # Overall stats
    total_samples = conf_matrix.sum()
    correct = np.trace(conf_matrix)
    wrong = total_samples - correct
    accuracy = correct / total_samples * 100
    
    print(f"\n📊 Overall Performance:")
    print(f"  Total samples: {int(total_samples)}")
    print(f"  Correctly classified: {int(correct)} ({accuracy:.2f}%)")
    print(f"  Misclassified: {int(wrong)} ({100-accuracy:.2f}%)")
    print(f"  Confusion matrix shape: {conf_matrix.shape}")
    
    # Per-class analysis
    print(f"\n🔍 Per-Class Error Analysis:")
    print(f"{'Class':<8} {'Fault Code':<35} {'Errors':<12} {'Accuracy':<12}")
    print("-" * 90)
    
    errors_list = []
    for i in range(num_classes):
        total = conf_matrix[i].sum()
        correct_i = conf_matrix[i, i]
        wrong_i = total - correct_i
        acc_i = correct_i / total * 100 if total > 0 else 0
        
        fault_desc = fault_codes.get(i, f'Class {i}')
        
        if wrong_i > 0:
            errors_list.append((i, wrong_i, total, acc_i, fault_desc))
            print(f"{i:<8} {fault_desc:<35} {wrong_i}/{int(total):<8} {acc_i:>6.2f}%")
    
    # Sort by error rate
    errors_list.sort(key=lambda x: x[1], reverse=True)
    
    print(f"\n⚠️  Most Challenging Classes (Highest Error Rate):")
    for i, (cls, errors, total, acc, desc) in enumerate(errors_list[:5], 1):
        print(f"  {i}. Class {cls} ({desc}): {errors} errors, {acc:.2f}% accuracy")
    
    # Best performing classes
    best_classes = []
    for i in range(num_classes):
        total = conf_matrix[i].sum()
        correct_i = conf_matrix[i, i]
        acc_i = correct_i / total * 100 if total > 0 else 0
        if acc_i >= 99.5:
            best_classes.append((i, acc_i, fault_codes.get(i, f'Class {i}')))
    
    if best_classes:
        print(f"\n✅ Best Performing Classes (≥99.5% accuracy):")
        for cls, acc, desc in best_classes:
            print(f"  Class {cls} ({desc}): {acc:.2f}%")
    
    # Confusion pairs (which classes get confused)
    print(f"\n🔄 Most Common Confusions:")
    confusion_pairs = []
    for i in range(num_classes):
        for j in range(num_classes):
            if i != j and conf_matrix[i, j] > 0:
                confusion_pairs.append((i, j, conf_matrix[i, j]))
    
    confusion_pairs.sort(key=lambda x: x[2], reverse=True)
    for i, (true_class, pred_class, count) in enumerate(confusion_pairs[:10], 1):
        true_desc = fault_codes.get(true_class, f'Class {true_class}')
        pred_desc = fault_codes.get(pred_class, f'Class {pred_class}')
        print(f"  {i}. True: {true_desc} → Predicted as: {pred_desc} ({int(count)} times)")
    
    print("=" * 90)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Analyze model results in detail')
    parser.add_argument('--model', type=str, required=True, 
                       help='Model name (e.g., B-DWT-AG-16-20)')
    parser.add_argument('--results-dir', type=str, default='results/metrics',
                       help='Directory containing result JSON files')
    
    args = parser.parse_args()
    analyze_model_results(args.model, args.results_dir)