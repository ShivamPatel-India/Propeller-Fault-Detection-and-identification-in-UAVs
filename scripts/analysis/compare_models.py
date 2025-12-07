"""
Compare multiple trained models
"""
import json
import glob
from pathlib import Path
import pandas as pd

def compare_models(results_dir='results/metrics'):
    """Generate comparison table of all trained models"""
    
    result_files = glob.glob(str(Path(results_dir) / "*_results.json"))
    
    if not result_files:
        print("No results found!")
        return
    
    data = []
    for file in sorted(result_files):
        with open(file, 'r') as f:
            results = json.load(f)
        
        data.append({
            'Model': results['model_name'],
            'Accuracy': f"{results['test_results']['accuracy']*100:.2f}%",
            'Precision': f"{results['test_results']['precision']:.4f}",
            'Recall': f"{results['test_results']['recall']:.4f}",
            'F1-Score': f"{results['test_results']['f1_score']:.4f}",
            'QAC': f"{results['test_results']['qac']:.4f}",
            'QACT': f"{results['test_results']['qact']:.4f}",
            'Inference (ms)': f"{results['test_results']['avg_inference_time_ms']:.3f}",
            'Real-time': '✓' if results['test_results']['real_time_feasible'] else '✗'
        })
    
    df = pd.DataFrame(data)
    
    print("\n" + "=" * 120)
    print("MODEL COMPARISON SUMMARY")
    print("=" * 120)
    print(df.to_string(index=False))
    print("=" * 120)
    
    # Save to CSV
    csv_path = Path(results_dir) / "model_comparison.csv"
    df.to_csv(csv_path, index=False)
    print(f"\n✓ Comparison saved to: {csv_path}")

if __name__ == "__main__":
    compare_models()